# OpenClaw Skills Config Snippets (examples)

## Add extra skill directories
{
  "skills": {
    "load": {
      "extraDirs": ["~/my-skill-packs/skills"],
      "watch": true
    }
  }
}

## Enable/disable a specific skill and inject env (host runs)
{
  "skills": {
    "entries": {
      "my-skill": {
        "enabled": true,
        "env": {
          "MY_API_KEY": "set_me"
        }
      }
    }
  }
}

## Sandbox note
If the session is sandboxed, host env is not inherited. Put env into your sandbox docker env config.
