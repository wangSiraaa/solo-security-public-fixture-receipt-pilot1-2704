from pathlib import Path
from tempfile import TemporaryDirectory
from studio import modeler, rebuilder

with TemporaryDirectory() as directory:
    root = Path(directory)
    modeler.build_all(str(root))
    outputs = [
        rebuilder.rebuild(str(root / "models" / part), str(root / "outbound"), verbose=False)
        for part in ("aid1", "aid1b")
    ]
    assert all(audit["ok"] for audit in outputs)
    assert outputs[0]["sha256"] == outputs[1]["sha256"]
print("Two legitimate teaching fixtures sharing the public shape produce the same releasable model.")
