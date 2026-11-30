from dataclasses import dataclass
import json
import os
import pathlib


@dataclass
class Builder:
    root: pathlib.Path
    cap: int = 200

    def source(self) -> str:
        raw = (self.root / "entry.txt").read_text(encoding="utf-8").strip()
        if not raw:
            raise SystemExit("entry.txt is empty")
        if len(raw) > self.cap:
            raise SystemExit(f"entry exceeds {self.cap} characters")
        return raw

    def deliver(self) -> pathlib.Path:
        out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        out.mkdir(parents=True, exist_ok=True)
        target = out / "entry.txt"
        target.write_text(self.source(), encoding="utf-8")
        return target


def main():
    builder = Builder(pathlib.Path(__file__).resolve().parent)
    target = builder.deliver()
    print(json.dumps({"ok": True, "wrote": str(target), "chars": len(target.read_text(encoding="utf-8").strip())}))


if __name__ == "__main__":
    main()
