import subprocess

class ShadhinAgent:
    """
    A simple autonomous coding agent.
    """

    def __init__(self):
        """
        Initializes the Shadhin agent.
        """
        pass

    def run_c_program(self, program_path):
        """
        Compiles and runs a C program using the ARM toolchain.
        """
        program_name = program_path.split("/")[-1].split(".")[0]
        binary_path = f"/tmp/{program_name}"

        # Compile the C program using the ARM cross-compiler
        compile_command = [
            "aarch64-linux-gnu-gcc",
            "-static",
            program_path,
            "-o",
            binary_path,
        ]
        print(f"Executing command: {' '.join(compile_command)}")
        compile_result = subprocess.run(compile_command, capture_output=True, text=True)

        if compile_result.returncode != 0:
            print(f"Error compiling C program: {compile_result.stderr}")
            return

        # Run the compiled binary using QEMU
        run_command = ["qemu-aarch64", binary_path]
        print(f"Executing command: {' '.join(run_command)}")
        run_result = subprocess.run(run_command, capture_output=True, text=True)

        if run_result.returncode != 0:
            print(f"Error running ARM binary: {run_result.stderr}")
            return

        print(f"Output of ARM binary:\n{run_result.stdout}")

    def run(self):
        """
        Runs the agent's main loop.
        """
        print("Shadhin Agent: Initializing...")
        self.run_c_program("shadhin/workspace/hello.c")
        print("Shadhin Agent: Task complete.")

if __name__ == "__main__":
    agent = ShadhinAgent()
    agent.run()
