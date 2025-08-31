# import subprocess
# import os
# import tempfile
# from django.http import JsonResponse

# classname = "Main"

# def compile_and_run_java(input_data, java_code):
#     # print(java_code)
#     with tempfile.TemporaryDirectory() as temp_dir:
#         java_file_path = os.path.join(temp_dir, f"{classname}.java")
        
#         # Write the Java code to a file
#         try:
#             with open(java_file_path, 'w') as java_file:
#                 java_file.write(java_code)

#             # Compile the Java code
#             compile_process = subprocess.run(
#                 ["javac", java_file_path],
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE
#             )

#             if compile_process.returncode != 0:
#                 return {"error": compile_process.stderr.decode().strip()}

#             # Clean the input data
#             cleaned_input = input_data.strip() + '\n'

#             # Run the compiled Java program with input
#             run_process = subprocess.run(
#                 ["java", "-cp", temp_dir, classname],
#                 input=cleaned_input,
#                 text=True,
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE
#             )

#             if run_process.returncode != 0:
#                 return {"error": run_process.stderr.decode().strip()}

#             return {"output": run_process.stdout.strip()}

#         except Exception as e:
#             return {"error": str(e)}


# def compile_java_code(request, input_data, code):
#     # print(input_data)
#     # print(code)
#     if not code:
#         return JsonResponse({"error": "No code provided."})

#     result = compile_and_run_java(input_data, code)
#     # print(result)
#     if "error" in result:
#         return JsonResponse({"error": result["error"]})

#     return JsonResponse({"output": result["output"]})



# # def compile_and_run_python(input_data, python_code):
# #     # Prepare input data
# #     inputs = input_data.strip().splitlines()  # Split input by lines
# #     cleaned_input = '\n'.join(inputs) + '\n'

# #     with tempfile.TemporaryDirectory() as temp_dir:
# #         python_file_path = os.path.join(temp_dir, "script.py")

# #         # Step 1: Write the Python code to a file
# #         try:
# #             with open(python_file_path, 'w') as python_file:
# #                 python_file.write(python_code)
# #         except Exception as e:
# #             return {"error": f"Error writing Python file: {str(e)}"}

# #         # Step 2: Run the Python script
# #         run_process = subprocess.run(
# #             ["python", python_file_path],
# #             input=cleaned_input,
# #             text=True,
# #             stdout=subprocess.PIPE,
# #             stderr=subprocess.PIPE
# #         )

# #         if run_process.returncode != 0:
# #             return {"error": run_process.stderr.strip()}  # Return run error

# #         output = run_process.stdout.strip()
# #         return {"output": output}

# import os
# import subprocess
# import sys
# import tempfile

# def compile_and_run_python(input_data, python_code):
#     with tempfile.TemporaryDirectory() as temp_dir:
#         python_file_path = os.path.join(temp_dir, "script.py")

#         # Step 1: Write Python code to a file
#         try:
#             with open(python_file_path, 'w') as python_file:
#                 python_file.write(python_code + '\n')  # Ensure newline at the end
#         except Exception as e:
#             return {"error": f"Error writing Python file: {str(e)}"}

#         # Step 2: Run the Python script
#         try:
#             run_process = subprocess.run(
#                 [sys.executable, python_file_path],  # Use correct Python path
#                 input=input_data + "\n",  # Ensure input ends with a newline
#                 text=True,
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE
#             )

#             # Capture and return errors
#             if run_process.returncode != 0:
#                 return {"error": run_process.stderr.strip()} 

#             # Capture and return output
#             output = run_process.stdout.strip()
#             if not output:
#                 return {"error": "Execution returned empty output. Debug input/output."}  

#             return {"output": output}

#         except Exception as e:
#             return {"error": f"Error executing Python script: {str(e)}"}

    
# def compile_python_code(request, input_data, code):
#     if not code:
#         return JsonResponse({"error": "No code provided."})

#     result = compile_and_run_python(input_data, code)

#     if "error" in result:
#         return JsonResponse({"error": result["error"]})

#     return JsonResponse({"output": result["output"]})


# # import os
# # import subprocess
# # import platform
# # from django.http import JsonResponse

# # def compile_c_code( input_data, code):
# #     # Ensure code is provided
# #     if not code.strip():
# #         return JsonResponse({"error": "No code provided."}, status=400)

# #     # Use a fixed directory for testing purposes
# #     fixed_temp_dir = r"C:\temp"
    
# #     # Step 1: Check if the directory exists, otherwise create it
# #     if not os.path.exists(fixed_temp_dir):
# #         try:
# #             os.makedirs(fixed_temp_dir)
            
# #         except Exception as e:
# #             return JsonResponse({"error": f"Failed to create directory: {e}"}, status=500)

# #     # Step 2: Define file paths for the C source file and the binary
# #     c_file_path = os.path.join(fixed_temp_dir, "main.c")
# #     if platform.system() == 'Windows':
# #         binary_path = os.path.join(fixed_temp_dir, "main.exe")
# #     else:
# #         binary_path = os.path.join(fixed_temp_dir, "main")

# #     try:
# #         # Step 3: Write the C code to a temporary file
# #         with open(c_file_path, 'w') as c_file:
# #             c_file.write(code)

# #         # Check if the file was written successfully
# #         if not os.path.exists(c_file_path):
            
# #             return JsonResponse({"error": f"Failed to write the C file: {c_file_path}"}, status=500)

# #         # Step 4: Check if gcc is available
# #         if platform.system() == 'Windows':
# #             gcc_command = "gcc"
# #         else:
# #             gcc_command = "/usr/bin/gcc"  # Modify if necessary for Unix-based systems

# #         # Verify if gcc is in PATH
# #         try:
# #             subprocess.run([gcc_command, "--version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
# #         except subprocess.CalledProcessError as e:
# #             return JsonResponse({"error": f"GCC not found or failed to execute. Error: {e.stderr.decode('utf-8')}"}, status=400)

# #         # Step 5: Determine the compile command based on the platform
# #         if platform.system() == 'Windows':
# #             gcc_path = r"C:\msys64\mingw64\bin\gcc"  # For 64-bit
# #             compile_command = [gcc_path, c_file_path, "-o", binary_path]
# #         else:
# #            compile_command = [gcc_command, c_file_path, "-o", binary_path]


# #         # Step 6: Compile the C code
        
# #         compile_process = subprocess.run(
# #             compile_command,
# #             stdout=subprocess.PIPE, stderr=subprocess.PIPE
# #         )

# #         # Log the compile output and errors
# #         compile_stdout = compile_process.stdout.decode('utf-8')
# #         compile_stderr = compile_process.stderr.decode('utf-8')
# #           # Log stderr for debugging

# #         if compile_process.returncode != 0:
# #             # Compilation failed, log and return the error
# #             return JsonResponse({"error": compile_stderr}, status=400)

# #         # Step 7: Check if the binary was created
# #         if not os.path.exists(binary_path):
# #              # Log for debugging
# #             return JsonResponse({"error": "Compilation failed, binary not found."}, status=400)

# #         # Ensure the binary is executable (especially on Unix-based systems)
# #         if platform.system() != 'Windows':
# #             os.chmod(binary_path, 0o755)  # Make binary executable

# #         # Step 8: Run the compiled binary with the given input
        
# #         run_process = subprocess.run(
# #             [binary_path],  # Use binary_path here
# #             input=input_data.encode('utf-8'),
# #             stdout=subprocess.PIPE,
# #             stderr=subprocess.PIPE
# #         )

# #         if run_process.returncode != 0:
# #             # Runtime error, capture the error message
# #             run_error_message = run_process.stderr.decode('utf-8')
# #             # Log for debugging
# #             return JsonResponse({"error": run_error_message}, status=400)

# #         # Step 9: Capture and return the output
# #         output = run_process.stdout.decode('utf-8').strip()
# #         return JsonResponse({"output": output})

# #     except Exception as e:
# #         # Handle any unexpected errors
# #         return JsonResponse({"error": str(e)}, status=500)

# #     # In case something goes wrong in the final steps
# #     return JsonResponse({"error": "An unexpected error occurred."}, status=500)

# import os
# import subprocess
# import platform
# from django.http import JsonResponse

# def compile_c_code(input_data, code):
#     # Ensure code is provided
#     if not code.strip():
#         return JsonResponse({"error": "No code provided."}, status=400)

#     # Optionally, use a fixed directory for testing purposes
#     fixed_temp_dir = r"C:\temp"
    
#     # Step 1: Check if the directory exists, otherwise create it
#     if not os.path.exists(fixed_temp_dir):
#         try:
#             os.makedirs(fixed_temp_dir)
#             print(f"Directory created: {fixed_temp_dir}")
#         except Exception as e:
#             return JsonResponse({"error": f"Failed to create directory: {e}"}, status=500)

#     # Step 2: Define file paths for the C source file and the binary
#     c_file_path = os.path.join(fixed_temp_dir, "main.c")
#     binary_path = os.path.join(fixed_temp_dir, "main")

#     try:
#         # Step 3: Write the C code to a temporary file
#         print(f"Attempting to write C code to {c_file_path}")
#         with open(c_file_path, 'w') as c_file:
#             c_file.write(code)

#         # Check if the file was written successfully
#         if not os.path.exists(c_file_path):
#             print(f"File {c_file_path} does not exist!")
#             return JsonResponse({"error": f"Failed to write the C file: {c_file_path}"}, status=500)

#         print(f"File written successfully: {os.path.exists(c_file_path)}")

#         # Log file paths for debugging
#         print(f"C file path: {c_file_path}")
#         print(f"Binary path: {binary_path}")

#         # Step 4: Determine the compile command based on the platform
#         if platform.system() == 'Windows':
#             gcc_path = r"C:\msys64\mingw64\bin\gcc"  # For 64-bit
#             compile_command = [gcc_path, "-v", c_file_path, "-o", binary_path, "-Wl,--subsystem,console"]
#         else:
#             compile_command = ["gcc", c_file_path, "-o", binary_path]

#         # Step 5: Compile the C code with verbose flag
#         print(f"Running compile command: {' '.join(compile_command)}")
#         compile_process = subprocess.run(
#             compile_command,
#             stdout=subprocess.PIPE, stderr=subprocess.PIPE
#         )

#         # Log the compile output and errors
#         compile_stdout = compile_process.stdout.decode('utf-8')
#         compile_stderr = compile_process.stderr.decode('utf-8')
#         print(f"Compile stdout: {compile_stdout}")  # Log stdout for debugging
#         print(f"Compile stderr: {compile_stderr}")  # Log stderr for debugging

#         if compile_process.returncode != 0:
#             # Compilation failed, log and return the error
#             return JsonResponse({"error": compile_stderr}, status=400)

#         # Step 6: Check if the binary was created
#         if not os.path.exists(binary_path):
#             print(f"Binary not found: {binary_path}")  # Log for debugging
#             return JsonResponse({"error": "Compilation failed, binary not found."}, status=400)

#         # Ensure the binary is executable (especially on Unix-based systems)
#         if platform.system() != 'Windows':
#             os.chmod(binary_path, 0o755)  # Make binary executable

#         # Step 7: Run the compiled binary with the given input
#         print(f"Running the binary: {binary_path}")
#         run_process = subprocess.run(
#             [binary_path],
#             input=input_data.encode('utf-8'),
#             stdout=subprocess.PIPE,
#             stderr=subprocess.PIPE
#         )

#         if run_process.returncode != 0:
#             # Runtime error, capture the error message
#             run_error_message = run_process.stderr.decode('utf-8')
#             print(f"Runtime Error: {run_error_message}")  # Log for debugging
#             return JsonResponse({"error": run_error_message}, status=400)

#         # Step 8: Capture and return the output
#         output = run_process.stdout.decode('utf-8').strip()
#         print(f"Program Output: {output}")  # Log for debugging
#         return JsonResponse({"output": output})

#     except Exception as e:
#         # Handle any unexpected errors
#         print(f"Unexpected Error: {str(e)}")  # Log for debugging
#         return JsonResponse({"error": str(e)}, status=500)

#     # In case something goes wrong in the final steps
#     return JsonResponse({"error": "An unexpected error occurred."}, status=500)




# Backup


import subprocess
import os
import tempfile
from django.http import JsonResponse

classname = "Main"

def compile_and_run_java(input_data, java_code):
    # print(java_code)
    with tempfile.TemporaryDirectory() as temp_dir:
        java_file_path = os.path.join(temp_dir, f"{classname}.java")
        
        # Write the Java code to a file
        try:
            with open(java_file_path, 'w') as java_file:
                java_file.write(java_code)

            # Compile the Java code
            compile_process = subprocess.run(
                ["javac", java_file_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            if compile_process.returncode != 0:
                return {"error": compile_process.stderr.decode().strip()}

            # Clean the input data
            cleaned_input = input_data.strip() + '\n'

            # Run the compiled Java program with input
            run_process = subprocess.run(
                ["java", "-cp", temp_dir, classname],
                input=cleaned_input,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            if run_process.returncode != 0:
                return {"error": run_process.stderr.decode().strip()}

            return {"output": run_process.stdout.strip()}

        except Exception as e:
            return {"error": str(e)}


def compile_java_code(request, input_data, code):
    # print(input_data)
    # print(code)
    if not code:
        return JsonResponse({"error": "No code provided."})

    result = compile_and_run_java(input_data, code)
    # print(result)
    if "error" in result:
        return JsonResponse({"error": result["error"]})

    return JsonResponse({"output": result["output"]})



def compile_and_run_python(input_data, python_code):
    # Prepare input data
    inputs = input_data.strip().splitlines()  # Split input by lines
    cleaned_input = '\n'.join(inputs) + '\n'

    with tempfile.TemporaryDirectory() as temp_dir:
        python_file_path = os.path.join(temp_dir, "script.py")

        # Step 1: Write the Python code to a file
        try:
            with open(python_file_path, 'w') as python_file:
                python_file.write(python_code)
        except Exception as e:
            return {"error": f"Error writing Python file: {str(e)}"}

        # Step 2: Run the Python script
        run_process = subprocess.run(
            ["python", python_file_path],
            input=cleaned_input,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        if run_process.returncode != 0:
            return {"error": run_process.stderr.strip()}  # Return run error

        output = run_process.stdout.strip()
        print("Program Output:", output)  # Debugging
        return {"output": output}
    
def compile_python_code(request, input_data, code):
    if not code:
        return JsonResponse({"error": "No code provided."})

    result = compile_and_run_python(input_data, code)

    if "error" in result:
        return JsonResponse({"error": result["error"]})

    return JsonResponse({"output": result["output"]})
import os
import subprocess
import tempfile
from django.http import JsonResponse

def compile_c_code(input_data, code):
    # Ensure code is provided
    if not code.strip():
        return {"error": "No code provided."}

    # Create a temporary directory to store the code and compiled binary
    with tempfile.TemporaryDirectory() as temp_dir:
        c_file_path = os.path.join(temp_dir, "main.c")
        binary_path = os.path.join(temp_dir, "main")

        try:
            # Step 1: Write the C code to a temporary file
            with open(c_file_path, 'w') as c_file:
                c_file.write(code)

            # Step 2: Compile the C code
            compile_process = subprocess.run(
                ["gcc", c_file_path, "-o", binary_path, "-Wl,--subsystem,console"],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE
            )

            if compile_process.returncode != 0:
                # Compilation failed
                error_message = compile_process.stderr.decode('utf-8')
                print("Compilation Error:", error_message)
                return {"error": error_message}

            # Step 3: Run the compiled binary with the given input
            run_process = subprocess.run(
                [binary_path],
                input=input_data.encode('utf-8'),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            if run_process.returncode != 0:
                # Runtime error
                error_message = run_process.stderr.decode('utf-8')
                print("Runtime Error:", error_message)
                return {"error": error_message}

            # Step 4: Capture and return the output
            output = run_process.stdout.decode('utf-8').strip()
            print("Program Output:", output)  # Debugging
            return {"output": output}

        except Exception as e:
            # Handle any unexpected errors
            print("Unexpected Error:", str(e))
            return {"error": str(e)}

    return {"error": "An unexpected error occurred."}


# def compile_c_code(request,input_data, code):
#     c_code = code
#     print('fghjk')
#     print(input_data)
#     print('dfghjk')
#     print(c_code)
#     if not c_code:
#         return JsonResponse({"error": "No code provided."})

#     with tempfile.TemporaryDirectory() as temp_dir:
#         c_file_path = os.path.join(temp_dir, "main.c")  # Name of the C file
#         try:
#             # Step 1: Write the C code to a file
#             with open(c_file_path, 'w') as c_file:
#                 c_file.write(c_code)

#             # Step 2: Compile the C code using gcc
#             compile_process = subprocess.run(
#             ["gcc", c_file_path, "-o", os.path.join(temp_dir, "main"), "-Wl,--subsystem,console"],
#             stdout=subprocess.PIPE,
#             stderr=subprocess.PIPE
#             )
#             print('compiler')
#             print(compile_process)
            
#             # Check if there are any compilation errors
#             if compile_process.returncode != 0:
#                 return JsonResponse({"error": compile_process.stderr.decode('utf-8')})
#             # Step 3: Run the compiled C program
#             run_process = subprocess.run(
#                 [os.path.join(temp_dir, "main")],
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE,
#                 input=input_data.encode('utf-8') if input_data else None  # Pass input data if provided
#             )
#             print(run_process)
#             # Step 4: Capture the output or any runtime errors
#             if run_process.returncode != 0:
#                 return JsonResponse({"error": run_process.stderr.decode('utf-8')})

#             output = run_process.stdout.decode('utf-8')
#             return JsonResponse({"output": output})

#         except FileNotFoundError as fnf_error:
#             return JsonResponse({"error": f"File not found: {str(fnf_error)}"})
#         except Exception as e:
#             return JsonResponse({"error": str(e)})

#     return JsonResponse({"error": "An unexpected error occurred."})


# import os
# import subprocess
# import tempfile
# from django.http import JsonResponse

# def compile_c_code(request, input_data, code):
#     c_code = code

#     if not c_code:
#         return JsonResponse({"error": "No code provided."})

#     with tempfile.TemporaryDirectory() as temp_dir:
#         c_file_path = os.path.join(temp_dir, "main.c")  # Name of the C file
#         try:
#             # Step 1: Write the C code to a file
#             with open(c_file_path, 'w') as c_file:
#                 c_file.write(c_code)

#             # Step 2: Compile the C code using gcc
#             compile_process = subprocess.run(
#                 ["gcc", c_file_path, "-o", os.path.join(temp_dir, "main")],
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE
#             )
            
#             # Check if there are any compilation errors
#             if compile_process.returncode != 0:
#                 return JsonResponse({"error": compile_process.stderr.decode('utf-8')})

#             # Step 3: Run the compiled C program
#             run_process = subprocess.run(
#                 [os.path.join(temp_dir, "main")],
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.PIPE,
#                 input=input_data.encode('utf-8') if input_data else None  # Pass input data if provided
#             )
            
#             # Step 4: Capture the output or any runtime errors
#             if run_process.returncode != 0:
#                 return JsonResponse({"error": run_process.stderr.decode('utf-8')})

#             output = run_process.stdout.decode('utf-8')
#             return JsonResponse({"output": output})

#         except FileNotFoundError as fnf_error:
#             return JsonResponse({"error": f"File not found: {str(fnf_error)}"})
#         except Exception as e:
#             return JsonResponse({"error": str(e)})

#     return JsonResponse({"error": "An unexpected error occurred."})
