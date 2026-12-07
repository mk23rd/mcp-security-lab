# MCP security inventory lab
AI-assisted portfolio prototype exposing a single read-only FastMCP tool over synthetic endpoint records.

```sh
python -m pip install -r requirements.txt
python server.py
```
Configure an MCP client to launch the script via stdio, then call `get_endpoint_context` with `lab-01`. Run `python -m unittest -v` for the dependency-free inventory tests. MCP transport and client integration have not been tested here. Real LDAP, Wazuh and patch APIs are not connected. No write tools or secrets are included.
