"""Isolated worker. The host owns credentials, authorisation and I/O."""
import json
from pathlib import Path
import sys

from family import profile, review, plan, assess
from firmware import release_model, compare

MANIFEST = json.loads(Path("kamirucho.json").read_text())


class Worker:
    def process(self, request):
        op = request["op"]
        if op == "describe":
            self.config = request["config"]
            self.cameras = set(request["cameras"])
            return dict(id=MANIFEST["id"], version=MANIFEST["version"])
        if op == "ping":
            return {}
        if request.get("camera") not in self.cameras:
            raise ValueError("assignment")
        info = profile(request["model"], request["firmware"])
        if op == "profile":
            return dict(info, releaseModel=release_model(request["model"]))
        if op == "wifi":
            # The host never forwards network identifiers, keys or raw scans.
            if (not info["supported"] or self.config.get("allowWifi") is not True
                    or request.get("privacy") != "off"
                    or request.get("operation") not in ("scan", "switch", "verify")):
                raise ValueError("wifi")
            return dict(operation=request["operation"])
        if op == "releases":
            return compare(request["model"], request["firmware"], request["revision"],
                           request["region"], request["page"])
        if op == "assess" and info["supported"]:
            return assess(request["sources"])
        writable = self.config["allowChanges"] is True
        if op == "review":
            return review(info, request["values"], writable)
        if op == "plan":
            return plan(info, request["values"], request["field"],
                        request["previous"], request["value"], writable)
        raise ValueError("operation")


def main():
    worker = Worker()
    for line in sys.stdin:
        msg = json.loads(line)
        reply = dict(api=1, ticket=msg.get("ticket"), ok=False)
        try:
            if msg["api"] == 1:
                reply.update(worker.process(msg))
                reply["ok"] = True
        except Exception:
            pass
        print(json.dumps(reply, allow_nan=False, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
