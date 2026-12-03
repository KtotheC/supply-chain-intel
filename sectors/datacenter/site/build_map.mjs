// Precompute map geometry and merge permits + SEC edges into site/data.json.
// Run from the repo root: node sectors/datacenter/site/build_map.mjs
import fs from "fs";
import { geoAlbersUsa, geoPath } from "d3-geo";
import { feature, mesh } from "topojson-client";

const here = new URL(".", import.meta.url).pathname;
const [statesF, permitsF, outF] = process.argv.length > 2 ? process.argv.slice(2)
  : [here + "states.json", here + "../data/permits.json", here + "data.json"];
const us = JSON.parse(fs.readFileSync(statesF));
const proj = geoAlbersUsa().scale(1300).translate([487.5, 305]); // matches us-atlas albers files
const path = geoPath(); // albers file is pre-projected
const r1 = s => s.replace(/(\d+\.\d)\d+/g, "$1");
const land = r1(path(feature(us, us.objects.nation)));
const borders = r1(path(mesh(us, us.objects.states, (a, b) => a !== b)));

const permits = JSON.parse(fs.readFileSync(permitsF)).map(p => {
  const xy = proj([p.lon, p.lat]);
  return xy ? { ...p, x: +xy[0].toFixed(1), y: +xy[1].toFixed(1) } : null;
}).filter(Boolean);

fs.writeFileSync(outF, JSON.stringify({ map: { land, borders, w: 975, h: 610 }, permits }));
console.error(`permits on map: ${permits.length}`);
