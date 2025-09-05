# Gemini Cloud Deploy Config Generator

This tool provides a Gemini CLI command (`\clouddeploy`) to automatically generate `deploy-config.yaml` files from a `clouddeploy.yaml` source.

## Installation

You can install this tool directly from GitHub using `pip`:

```bash
pip install git+https://github.com/menahyouyeah/gemini-cloud-deploy.git
```

This will install the `clouddeploy-generator` command onto your system.

## Gemini CLI Configuration

After installing the package, you need to tell the Gemini CLI how to use it. Create or update your `~/.gemini/gemini-extension.json` file with the following configuration:

```json
{
  "name": "Cloud Deploy Config Generator",
  "description": "Generates clouddeploy.yaml files.",
  "author": "menahyouyeah",
  "commands": [
    {
      "name": "clouddeploy",
      "description": "Generates a deploy-config.yaml from a clouddeploy.yaml file.",
      "executable": ["clouddeploy-generator", "clouddeploy"]
    }
  ]
}
```

**Note:** The `executable` path assumes that the `clouddeploy-generator` script installed by `pip` is available in your system's `PATH`.

## Usage

Once installed and configured, you can use the command in the Gemini CLI:

```
\clouddeploy /path/to/your/clouddeploy.yaml
```
