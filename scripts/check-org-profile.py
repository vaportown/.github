"""Validate the public organization profile's Vapor project links."""

from pathlib import Path
import re
from urllib.parse import urlsplit

profile = Path(__file__).resolve().parents[1] / "profile" / "README.md"
readme = profile.read_text(encoding="utf-8")
start = "<!-- hraness-products:start -->"
end = "<!-- hraness-products:end -->"
if readme.count(start) != 1 or readme.count(end) != 1:
    raise SystemExit("Expected one marked product list.")
before, after = readme.split(start)
if end in before:
    raise SystemExit("Product list markers are out of order.")

projects = after.split(end)[0]
repositories = re.findall(r"https://github\.com/vaportown/([a-z0-9-]+)\)", projects)
expected = {"vapor", "vapor-mac", "vapor-browser", "vapor-trail", "vapor-forum", "vapor-music"}
if set(repositories) != expected or len(repositories) != len(expected):
    raise SystemExit("Link each featured Vapor repository exactly once.")
for link in re.findall(r'https://[^\s"<>)]+', readme):
    url = urlsplit(link)
    if url.hostname == "hraness.com" or (
        url.hostname == "github.com" and url.path.split("/")[1:2] == ["hraness"]
    ):
        raise SystemExit("Use current Vapor links in the organization profile.")
