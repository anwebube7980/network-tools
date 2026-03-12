# Network Tools - Private & Local

Two **100% private, client-side tools** that run on your local network. No data ever leaves your browser.

## Available Tools

1. **JSON Parser** (`index.html`) - Format, minify, and validate JSON with syntax highlighting
2. **FortiGate Command Reference** (`fortigate.html`) - Searchable cheatsheet for FortiGate CLI commands

---

## JSON Parser Features

- **Fully Private**: All processing happens in your browser - no server-side processing, no data transmission
- **Format JSON**: Pretty-print JSON with proper indentation and syntax highlighting
- **Minify JSON**: Remove whitespace to reduce size
- **Validate JSON**: Check if JSON is valid and show structure details
- **Syntax Highlighting**: Color-coded JSON for easy reading
- **Dark/Light Mode**: Toggle between themes
- **Copy to Clipboard**: One-click copy of formatted output
- **Keyboard Shortcuts**: Fast workflow with keyboard commands
- **Auto-Format**: Automatically formats as you type (500ms debounce)

## FortiGate Command Reference Features

- **Intelligent Search**: Search by keywords, command names, or descriptions (e.g., "filter destination", "ike debug")
- **Category Filters**: Browse by VPN/IPsec, BGP, Routing, Diagnostics, Firewall, or System
- **Command Templates**: Variables you can customize (IP addresses, interfaces, etc.)
- **Related Commands**: See related commands for complete workflows
- **Quick Access**: One-click shortcuts to common command groups
- **Copy to Clipboard**: Copy commands instantly without comments
- **Dark/Light Mode**: Toggle between themes
- **Command Coverage**:
  - VPN/IPsec: IKE debugging, tunnel management, SA operations
  - BGP: Neighbor status, routes, clearing sessions
  - Routing: Routing tables, static routes, policy routes
  - Diagnostics: Packet sniffer, flow debugging, session tracking
  - Firewall: Policy management, policy matching, hit counters
  - System: Status, performance, backups, logs

## Quick Start

### 1. Start the Server

```bash
cd /home/andy/projects/json-parser
python3 server.py
```

### 2. Access from Any Device on Your Network

- **JSON Parser**:
  - http://localhost:8888/index.html
  - http://192.168.1.27:8888/index.html (or just http://192.168.1.27:8888/)

- **FortiGate Commands**:
  - http://localhost:8888/fortigate.html
  - http://192.168.1.27:8888/fortigate.html

### 3. Using JSON Parser

1. Paste your JSON into the left panel
2. Click "Format JSON" or wait for auto-formatting
3. View the formatted output in the right panel
4. Copy, minify, or validate as needed

### 4. Using FortiGate Command Reference

1. Use the search box to find commands (e.g., "ike debug", "filter destination")
2. Or click Quick Access shortcuts for common tasks
3. Or filter by category (VPN, BGP, Routing, etc.)
4. Click "Copy" button on any command to copy to clipboard
5. Click related commands to navigate to similar operations

## Keyboard Shortcuts

**JSON Parser:**
- **Ctrl/Cmd + Enter**: Format JSON
- **Ctrl/Cmd + M**: Minify JSON
- **Ctrl/Cmd + K**: Clear all

**FortiGate Commands:**
- **Ctrl/Cmd + K**: Focus search box
- **Escape**: Clear search

## Buttons

| Button | Description |
|--------|-------------|
| **Format JSON** | Pretty-print JSON with 2-space indentation |
| **Minify JSON** | Remove all whitespace and compress |
| **Validate Only** | Check if JSON is valid without formatting |
| **Copy Output** | Copy formatted output to clipboard |
| **Clear All** | Clear both input and output panels |
| **Toggle Theme** | Switch between dark and light mode |

## Privacy & Security

- **No Server Processing**: All JSON parsing happens in JavaScript in your browser
- **No Network Requests**: Zero external API calls or tracking
- **Local Network Only**: Server binds to your private network (192.168.1.27)
- **No Data Storage**: Nothing is saved or logged anywhere
- **Offline Capable**: Works even without internet connection

## Technical Details

### Architecture

- **Server**: Simple Python HTTP server (only serves static files)
- **Frontend**: Pure HTML/CSS/JavaScript (no frameworks)
- **Processing**: Native JavaScript `JSON.parse()` and `JSON.stringify()`
- **Port**: 8888 (configurable in `server.py`)

### File Structure

```
json-parser/
├── server.py        # Python HTTP server
├── index.html       # JSON formatter app
├── fortigate.html   # FortiGate command reference
└── README.md        # This documentation
```

### Requirements

- Python 3.6+ (already installed on your server)
- Any modern web browser (Chrome, Firefox, Safari, Edge)

## Advanced Usage

### Run Server on Different Port

Edit `server.py` and change:

```python
PORT = 8888  # Change to your preferred port
```

### Run Server in Background

```bash
# Start in background
nohup python3 server.py > /tmp/json-parser.log 2>&1 &

# Check if running
ps aux | grep server.py

# Stop server
pkill -f "python3 server.py"
```

### Auto-Start on Boot (systemd)

Create `/etc/systemd/system/json-parser.service`:

```ini
[Unit]
Description=JSON Parser Web Server
After=network.target

[Service]
Type=simple
User=andy
WorkingDirectory=/home/andy/projects/json-parser
ExecStart=/usr/bin/python3 /home/andy/projects/json-parser/server.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable json-parser
sudo systemctl start json-parser
sudo systemctl status json-parser
```

## Troubleshooting

### Port Already in Use

```bash
# Find process using port 8888
sudo lsof -i :8888

# Kill the process
sudo kill -9 <PID>
```

### Cannot Access from Other Devices

1. Check firewall:
   ```bash
   sudo ufw allow 8888/tcp
   ```

2. Verify server is listening on all interfaces (0.0.0.0):
   ```bash
   netstat -tuln | grep 8888
   ```

3. Check your device is on the same network (192.168.1.x)

### JSON Not Formatting

- Check browser console (F12) for JavaScript errors
- Ensure JSON is valid (missing quotes, trailing commas, etc.)
- Try the "Validate Only" button to see specific error message

## Examples

### Example 1: Format Minified JSON

**Input:**
```json
{"name":"John","age":30,"city":"New York","hobbies":["reading","gaming"]}
```

**Output:**
```json
{
  "name": "John",
  "age": 30,
  "city": "New York",
  "hobbies": [
    "reading",
    "gaming"
  ]
}
```

### Example 2: Validate Complex JSON

The validator will show:
- Type (Object/Array)
- Number of keys or array length
- Total size in bytes
- Any syntax errors with line numbers

### Example 3: FortiGate Command Search

**Search: "filter destination"**
- Shows "IKE Log Filter - Destination IP" command
- Shows related commands: source filter, clear filters, enable debug
- Click copy to get: `diagnose vpn ike log-filter dst-addr4 1.1.1.1`

**Search: "ike debug"**
- Shows complete IKE debugging workflow
- Enable debug, apply filters, disable debug
- Related commands for troubleshooting VPN issues

**Search: "bgp neighbor"**
- Shows all BGP neighbor commands
- View status, received routes, advertised routes
- Clear sessions, detailed neighbor info

## Why This Approach?

**Security**: Your JSON might contain sensitive data (API keys, credentials, personal info). This tool:
- Never sends data to any server
- Works completely offline
- Runs on your private network
- No logging or storage

**Simplicity**:
- No installation required
- No dependencies
- Single HTML file
- Works in any browser

**Performance**:
- Instant formatting (no network latency)
- Handles large JSON files (tested up to 10MB)
- Syntax highlighting for readability

## License

This is a simple utility tool - use it however you like.

## Support

For issues or improvements:
1. Check this README
2. View browser console for errors (F12)
3. Verify JSON syntax using the "Validate Only" button
