import modal

SWEAGENT_IMAGE = modal.Image.from_dockerfile("Dockerfile.sweagent")

app = modal.App("sweagent")

@app.function(image=SWEAGENT_IMAGE.add_local_dir(".", remote_path="/app"),
    gpu="L4",  # or "H100"
    timeout=60 * 30
)
#
#def run_single_instance(start: int, end: int):
#    import subprocess
#    import os
#    os.chdir("/app")
#
#    slice_str = f"{start}:{end}"
#    
#    assert os.path.exists("config/though_action_url.yaml"), "Missing config file."
#
#    subprocess.run(["find", ".", "-exec", "touch", "{}", "+"], check=True)
#
#    #command = [
#    #    "sweagent", "run",
#    #    "--config", "config/though_action_url.yaml",
#    #    #"--instances.dataset_name", "esquivelgor/datasetF1_SBL_T",
#    #    "--instances.slice", slice_str,
#    #    #"--instances.split", "test"
#    #]
#    command = [
#        "sweagent",
#        "run-batch",
#        "--config", "config/though_action_url.yaml",
#        "--instances.dataset_name", "esquivelgor/datasetF1_SBL_T",
#        "--num_workers", "1",
#        "--instances.slice", slice_str
#    ]
#
#    try:
#        subprocess.run(command, check=True)
#    except subprocess.CalledProcessError as e:
#        print("Subprocess failed:", e)


#@app.local_entrypoint()
#def main():
#    num_workers = 4
#    total = 4  # total instances to cover
#    chunk_size = total // num_workers
#
#    handles = []
#    for i in range(num_workers):
#        start = i * chunk_size
#        end = (i + 1) * chunk_size
#        handles.append(run_single_instance.spawn(start, end))
#
#    # Wait for all jobs to finish
#    for handle in handles:
#        handle.get()

#@modal.concurrent(max_inputs=10)
def run_sweagent():
    import subprocess
    import os

    os.chdir("/app")  

    # Optional: validate that config file exists
    assert os.path.exists("config/though_action_url.yaml"), "Missing config file."

    subprocess.run(["find", ".", "-exec", "touch", "{}", "+"], check=True)

    command = [
        "sweagent",
        "run-batch",
        "--config", "config/though_action_url.yaml",
        "--instances.dataset_name", "esquivelgor/datasetF1_SBL_T",
        "--num_workers", "1"
    ]

    #command = [
    #    "sweagent",
    #    "run-batch",
    #    "--config", "config/though_action_url.yaml",
    #    "--num_workers", "5",
    #    "--agent.model.per_instance_cost_limit", "0",
    #    #"--instances.type", "huggingface",
    #    "--instances.dataset_name", "esquivelgor/datasetF1_SBL_T",
    #    "--instances.slice", ":5",
    #    #"--instances.split", "test",
    #]

    subprocess.run(command, check=True)
#
#
#
