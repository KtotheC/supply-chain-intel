-- Core knowledge graph. Postgres 15+.
-- Every relationship row points at the evidence that supports it; nothing is stored
-- as a fact without a filing, a passage and a date behind it.

CREATE TABLE companies (
    id            BIGSERIAL PRIMARY KEY,
    cik           CHAR(10) UNIQUE,              -- SEC id; NULL for private or foreign companies
    name          TEXT NOT NULL,
    tickers       TEXT[] NOT NULL DEFAULT '{}',
    exchanges     TEXT[] NOT NULL DEFAULT '{}',
    sic           TEXT,
    sic_desc      TEXT,
    country       TEXT,
    is_public     BOOLEAN NOT NULL DEFAULT TRUE,
    aliases       TEXT[] NOT NULL DEFAULT '{}', -- names as they appear in other filings
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE sector_members (                 -- a company can sit in several sectors and tiers
    company_id    BIGINT NOT NULL REFERENCES companies(id),
    sector        TEXT NOT NULL,                -- datacenter, aviation, energy, water
    tier          TEXT NOT NULL,                -- sector-defined: chips, cooling, utility, ...
    source        TEXT NOT NULL,                -- universe | discovered | manual
    PRIMARY KEY (company_id, sector, tier)
);

CREATE TABLE filings (
    accession     TEXT PRIMARY KEY,             -- 0001234567-26-000123
    company_id    BIGINT NOT NULL REFERENCES companies(id),
    form          TEXT NOT NULL,                -- 10-K, 10-Q, 8-K, 20-F, EX-99.1 ...
    filed         DATE NOT NULL,
    period        DATE,
    url           TEXT NOT NULL,
    fetched_at    TIMESTAMPTZ,
    sha1          TEXT                          -- of the text the passages were cut from
);
CREATE INDEX ON filings (company_id, filed DESC);

-- One sentence (or window) from a filing that names another company.
CREATE TABLE passages (
    id            BIGSERIAL PRIMARY KEY,
    accession     TEXT NOT NULL REFERENCES filings(accession),
    char_offset   INTEGER NOT NULL,
    subject_id    BIGINT NOT NULL REFERENCES companies(id),   -- the filer
    object_id     BIGINT NOT NULL REFERENCES companies(id),   -- the company named
    matched_name  TEXT NOT NULL,
    text          TEXT NOT NULL,                -- exact passage, unedited
    UNIQUE (accession, char_offset, object_id)
);

-- A label on a passage. Several labellers can label the same passage; none overwrite.
CREATE TYPE rel_type AS ENUM ('supplies','purchases_from','competes_with','licenses_to','licenses_from','contract_with','partner','mentions');
CREATE TYPE confidence AS ENUM ('high','medium','low');
CREATE TABLE passage_labels (
    id            BIGSERIAL PRIMARY KEY,
    passage_id    BIGINT NOT NULL REFERENCES passages(id),
    labeller      TEXT NOT NULL,                -- rules:v2 | llm:<model>:<prompt> | human:<initials>
    type          rel_type NOT NULL,
    confidence    confidence NOT NULL,
    signals       TEXT[] NOT NULL DEFAULT '{}',
    products      TEXT[] NOT NULL DEFAULT '{}',
    exposure_pct  NUMERIC(5,2),                 -- object's share of subject's revenue, as disclosed
    purchase_share_pct NUMERIC(5,2),
    contract_value_usd NUMERIC(18,2),
    rationale     TEXT,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (passage_id, labeller)
);

-- The rolled-up relationship "subject <type> object", rebuilt from labels.
-- Label precedence: human > llm > rules.
CREATE TABLE relationships (
    id            BIGSERIAL PRIMARY KEY,
    subject_id    BIGINT NOT NULL REFERENCES companies(id),
    object_id     BIGINT NOT NULL REFERENCES companies(id),
    type          rel_type NOT NULL,
    confidence    confidence NOT NULL,
    corroborated  BOOLEAN NOT NULL DEFAULT FALSE,  -- object's own filing states the mirror relationship
    conflict      BOOLEAN NOT NULL DEFAULT FALSE,
    needs_review  BOOLEAN NOT NULL DEFAULT TRUE,
    exposure_pct  NUMERIC(5,2),
    exposure_date DATE,
    purchase_share_pct NUMERIC(5,2),
    contract_value_usd NUMERIC(18,2),
    passages      INTEGER NOT NULL,
    filings       INTEGER NOT NULL,
    first_seen    DATE NOT NULL,
    last_seen     DATE NOT NULL,
    updated_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (subject_id, object_id, type)
);
CREATE TABLE relationship_evidence (
    relationship_id BIGINT NOT NULL REFERENCES relationships(id) ON DELETE CASCADE,
    passage_id    BIGINT NOT NULL REFERENCES passages(id),
    rank          SMALLINT NOT NULL,            -- 1 = strongest evidence
    PRIMARY KEY (relationship_id, passage_id)
);

-- Size and liquidity, each with its own date and source. Never substituted for one another.
CREATE TABLE financial_snapshots (
    company_id    BIGINT NOT NULL REFERENCES companies(id),
    as_of         DATE NOT NULL,
    revenue_fy    NUMERIC(18,2),  revenue_fy_end DATE,
    net_income_fy NUMERIC(18,2),
    public_float  NUMERIC(18,2),  public_float_date DATE,  -- 10-K cover, non-affiliate value at Q2 end
    shares_out    NUMERIC(18,0),  shares_date DATE,
    cash          NUMERIC(18,2),  debt NUMERIC(18,2),  balance_sheet_date DATE,
    price         NUMERIC(14,4),  price_date DATE,
    market_cap    NUMERIC(18,2),                           -- price x shares_out
    enterprise_value NUMERIC(18,2),                        -- market_cap + debt - cash
    adv_usd_30d   NUMERIC(18,2),                           -- liquidity
    debt_purpose  TEXT CHECK (debt_purpose IN ('growth','survival','mixed','unknown')),
    source        TEXT NOT NULL,
    PRIMARY KEY (company_id, as_of)
);

-- Research: what we are testing, and the queue the recursive agent works through.
CREATE TABLE hypotheses (
    id            TEXT PRIMARY KEY,             -- matches research/hypotheses/<id>.md
    sector        TEXT NOT NULL,
    bottleneck    TEXT NOT NULL,
    status        TEXT NOT NULL DEFAULT 'open', -- open | supported | rejected | stale
    opened        DATE NOT NULL,
    notes         TEXT
);
CREATE TABLE candidates (
    company_id    BIGINT NOT NULL REFERENCES companies(id),
    hypothesis_id TEXT REFERENCES hypotheses(id),
    status        TEXT NOT NULL DEFAULT 'lead', -- lead | verified_supplier | rejected | watch
    reason        TEXT,
    added         DATE NOT NULL,
    PRIMARY KEY (company_id, hypothesis_id)
);
CREATE TABLE research_tasks (
    id            BIGSERIAL PRIMARY KEY,
    kind          TEXT NOT NULL,                -- fetch_filings | extract | classify | expand_suppliers | screen
    company_id    BIGINT REFERENCES companies(id),
    depth         SMALLINT NOT NULL DEFAULT 0,  -- hops upstream from the starting bottleneck
    parent_id     BIGINT REFERENCES research_tasks(id),
    status        TEXT NOT NULL DEFAULT 'queued',
    cost_usd      NUMERIC(10,4) NOT NULL DEFAULT 0,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    finished_at   TIMESTAMPTZ
);
