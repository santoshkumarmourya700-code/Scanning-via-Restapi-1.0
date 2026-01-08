import subprocess

def run_nmap(target):
    try:
        cmd = f"nmap -sV {target}"

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=True
        )

        if result.stdout:
            return result.stdout
        else:
            return result.stderr

    except Exception as e:
        return str(e)
