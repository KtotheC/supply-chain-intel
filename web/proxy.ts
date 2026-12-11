import { NextRequest, NextResponse } from "next/server";

/** A path with a broken percent sequence (for example /chains/%E0%A4%A) cannot be decoded by the router and would be a 500: answer 404 instead. */
export function proxy(req: NextRequest) {
  try {
    decodeURIComponent(new URL(req.url).pathname);
  } catch {
    return new NextResponse("Not found", { status: 404 });
  }
  return NextResponse.next();
}

export const config = { matcher: "/((?!_next/static|_next/image|favicon.ico).*)" };
