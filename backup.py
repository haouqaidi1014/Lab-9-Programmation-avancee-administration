import subprocess
import datetime

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"dump_universite_{ts}.sql"

subprocess.run([
    "mysqldump", "-u", "root", "-pHadil@A06_()",
    "--routines", "--triggers", "universite",
    "-r", filename
], check=True)

print("Backup saved to", filename)