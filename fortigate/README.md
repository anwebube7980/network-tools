# FortiGate Command Reference

A searchable cheatsheet for FortiGate CLI commands with intelligent search and filtering.

## Adding New Commands

All commands are stored in `commands.json`. To add a new command:

### 1. Edit commands.json

Open `commands.json` and add a new command object to the `commands` array:

```json
{
  "title": "Your Command Title",
  "description": "Brief description of what this command does",
  "category": "vpn|bgp|routing|diagnostic|firewall|system",
  "tags": ["tag1", "tag2", "tag3"],
  "commands": [
    "actual command line 1",
    "actual command line 2",
    "# Comments start with # and explain the command"
  ],
  "variables": {"VAR_NAME": "default_value"},
  "related": ["related_command_id_1", "related_command_id_2"]
}
```

### 2. Field Explanations

- **title** (required): Short descriptive title shown in the UI
- **description** (required): Longer explanation of what the command does
- **category** (required): One of: `vpn`, `bgp`, `routing`, `diagnostic`, `firewall`, `system`
- **tags** (required): Array of searchable keywords
- **commands** (required): Array of command lines (use `#` for comments)
- **variables** (optional): Object with variable names and default values (e.g., `{"IP": "1.1.1.1"}`)
- **related** (optional): Array of related command IDs for navigation

### 3. Command ID

The command ID is auto-generated from the title:
- Converts to lowercase
- Replaces all non-alphanumeric characters with underscores
- Example: "Enable IKE Debug" → "enable_ike_debug"

Use these IDs in the `related` field to link commands.

### 4. Example Command

```json
{
  "title": "Show Interface Statistics",
  "description": "Display detailed packet and error statistics for a specific interface",
  "category": "system",
  "tags": ["interface", "statistics", "counters", "errors"],
  "commands": [
    "get system interface | grep -A 20 '<INTERFACE>'",
    "# Or use: fnsysctl ifconfig <INTERFACE>",
    "# Example: fnsysctl ifconfig wan1"
  ],
  "variables": {"INTERFACE": "wan1"},
  "related": ["interface_list", "interface_details"]
}
```

### 5. Categories

Choose the most appropriate category:

- **vpn**: VPN, IPsec, IKE, SSL VPN
- **bgp**: BGP routing, neighbors, routes
- **routing**: Static routes, dynamic routing, policy routes
- **diagnostic**: Debugging, packet capture, flow analysis, sessions
- **firewall**: Firewall policies, NAT, security profiles
- **system**: System status, interfaces, performance, logs

### 6. Tags

Add relevant tags to make the command searchable:

- Protocol names: `ike`, `ipsec`, `bgp`, `ospf`
- Actions: `debug`, `enable`, `disable`, `clear`, `reset`
- Objects: `tunnel`, `neighbor`, `route`, `policy`, `session`
- Types: `filter`, `status`, `list`, `show`

### 7. Variables in Commands

If your command uses placeholders, wrap them in `<>` and define them in `variables`:

```json
{
  "commands": [
    "diagnose vpn ike log-filter dst-addr4 <IP>",
    "# Example: diagnose vpn ike log-filter dst-addr4 1.1.1.1"
  ],
  "variables": {"IP": "1.1.1.1"}
}
```

### 8. Testing Your Changes

After editing `commands.json`:

1. Save the file
2. Refresh the FortiGate page in your browser (Ctrl+F5)
3. Search for your new command
4. Verify it appears correctly
5. Test related command links work

### 9. JSON Validation

Make sure your JSON is valid:
- Use double quotes, not single quotes
- No trailing commas
- Escape special characters in strings

You can validate using the JSON Parser tool: http://192.168.1.27:8888/json-parser/

### 10. Current Command Count

The `commands.json` file currently contains **40 commands**. Add more as you discover useful FortiGate commands!

## Tips for Building Your Command Library

### Common FortiGate Commands to Add

**VPN & Tunnels:**
- SSL VPN status and logs
- VPN certificate management
- Phase 1/2 detailed views
- IPsec traffic selector testing

**Routing:**
- OSPF status and neighbors
- RIP information
- Multicast routing
- Route redistribution

**Security:**
- AV/IPS signatures
- Web filter status
- Application control
- SSL inspection

**High Availability:**
- HA status and sync
- Cluster information
- Failover testing

**Advanced Diagnostics:**
- CPU and memory profiling
- Disk I/O statistics
- Network throughput testing
- Hardware diagnostics

### Organizing Related Commands

Group related commands using the `related` field to create workflows:

Example workflow: **VPN Troubleshooting**
1. "Enable IKE Debug" → related: ["ike_log_filter_dst", "vpn_tunnel_list"]
2. "IKE Log Filter - Destination IP" → related: ["enable_ike_debug", "ike_log_filter_clear"]
3. "List VPN Tunnels" → related: ["vpn_tunnel_up", "ipsec_sa"]

This creates a natural navigation path for common tasks.

## File Structure

```
fortigate/
├── index.html        # Main FortiGate page (loads commands from JSON)
├── commands.json     # ← EDIT THIS FILE to add commands
└── README.md         # This file
```

## Backup Before Editing

Before making major changes to `commands.json`:

```bash
cp commands.json commands.json.backup
```

If something breaks, restore:

```bash
cp commands.json.backup commands.json
```

## Need Help?

- JSON syntax errors? Use the JSON Parser tool to validate
- Can't find a command? Check FortiGate documentation or run `?` in CLI
- Want to add a category? Edit the HTML file and update the filter buttons
