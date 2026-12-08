import os
from pathlib import Path
from tempfile import TemporaryDirectory
from studio import modeler, rebuilder
from workshop import station

with TemporaryDirectory() as directory:
    os.chdir(directory)
    root = Path("out")
    modeler.build_all(str(root))
    exported = rebuilder.rebuild(str(root / "models" / "aid1"), str(root / "outbound"), verbose=False)
    assert exported["ok"]
    passed = station.run_job(str(root / "jobs" / "aid1.job.json"), verbose=False)
    assert passed["decision"] == "SHIP" and passed["restore"]["closed"]
print("A normal teaching prop has a releasable surface and passes the independent fitting station.")
