import sys
import yaml
import os

def create_config_from_yaml_content(yaml_content: str):
  """Generates a deploy-config.yaml structure from clouddeploy.yaml content."""
  docs = list(yaml.safe_load_all(yaml_content))
  pipeline_data = next(
      (d for d in docs if d and d.get("kind") == "DeliveryPipeline"), None
  )

  if not pipeline_data:
    return None

  pipeline = pipeline_data.get("serialPipeline", {})
  stages = pipeline.get("stages", [])

  if not stages:
    return None

  has_profiles = any("profiles" in stage and stage["profiles"] for stage in stages)

  if has_profiles:
    profiles = []
    for stage in stages:
      if "targetId" in stage:
        target_id = stage["targetId"]
        profile_name = stage.get("profiles", [target_id])[0]
        profiles.append({
            "name": profile_name,
            "render": {"rawYaml": {"paths": [f"{target_id}.yaml"]}},
        })
    return {"profiles": profiles, "deploy": {"cloudRun": {}}}
  else:
    renders = []
    for stage in stages:
      if "targetId" in stage:
        target_id = stage["targetId"]
        renders.append(
            {"render": {"rawYaml": {"paths": [f"{target_id}.yaml"]}}}
        )
    if renders:
      for r in renders:
        r['deploy'] = {'cloudRun': {}}
    return renders

def main():
  """Main function to read a YAML file, process data, and write output."""
  try:
    if len(sys.argv) < 3:
      print(
          "Error: Please provide the path to the clouddeploy.yaml file.",
          file=sys.stderr,
      )
      return

    file_path = sys.argv[2]
    with open(file_path, "r") as f:
      input_yaml = f.read()

    output_data = create_config_from_yaml_content(input_yaml)

    if output_data:
      final_yaml_string = yaml.dump_all(
          output_data if isinstance(output_data, list) else [output_data],
          default_flow_style=False,
          sort_keys=False,
      )
      dir_name = os.path.dirname(file_path)
      output_file_path = os.path.join(dir_name, "deploy-config.yaml")
      
      with open(output_file_path, "w") as f:
        f.write(final_yaml_string)
      print(f"Successfully generated {output_file_path}")
    else:
      print(
          "Error: No valid DeliveryPipeline found in the input YAML.",
          file=sys.stderr,
      )
  except FileNotFoundError:
    path_for_error = sys.argv[2] if len(sys.argv) >= 3 else "the specified file"
    print(f"Error: File not found at {path_for_error}", file=sys.stderr)
  except Exception as e:
    print(f"An unexpected error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
  main()
