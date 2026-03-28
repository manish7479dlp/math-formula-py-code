import io
import contextlib
import traceback


def execute_python_code(code: str) -> str:
    """Executes a Python code string in a sandboxed namespace and returns stdout output.

    Args:
        code: The Python source code to execute.

    Returns:
        The captured stdout output, or a formatted error message if execution fails.
    """
    stdout_capture = io.StringIO()
    try:
        with contextlib.redirect_stdout(stdout_capture):
            exec_globals = {"__builtins__": __builtins__}
            exec(code, exec_globals)
        output = stdout_capture.getvalue().strip()
        return output if output else "Code executed successfully with no printed output."
    except Exception:
        return f"Execution error:\n{traceback.format_exc()}"
