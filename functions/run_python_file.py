import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    try:
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_working_directory = os.path.abspath(working_directory)
        if not abs_file_path.startswith(abs_working_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: File "{file_path}" not found.'
        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        completed_process = subprocess.run(
            ["uv", "run", f"{abs_file_path}"],
            cwd=abs_working_directory,
            text=True,
            timeout=30,
            stderr=subprocess.PIPE,
            stdout=subprocess.PIPE,
        )

        stdout = completed_process.stdout
        stderr = completed_process.stderr

        output = []
        if stdout:
            output.append(f"STDOUT:\n{stdout}")

        if stderr:
            output.append(f"stderr:\n{stderr}")

        if completed_process.returncode != 0:
            output.append(f"Process exited with code {completed_process.returncode}")

        if not output:
            return "No output produced."

        return "\n".join(output)

    except subprocess.TimeoutExpired:
        return f'Error: Execution of "{file_path}" timed out after 30 seconds'
    except Exception as e:
        return f"Error: executing Python file: {e}"
