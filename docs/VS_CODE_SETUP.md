# VS Code Workspace Configuration

This file helps you set up VS Code for optimal development experience.

## Recommended Extensions

Install these extensions for better development:

1. **Python** (ms-python.python)
   - Python language support and debugging
   - Install: Search "Python" in VS Code Extensions

2. **Pylance** (ms-python.vscode-pylance)
   - Advanced Python type checking
   - Install: Search "Pylance" in VS Code Extensions

3. **ES7+ React/Redux/React-Native snippets** (dsznajder.es7-react-js-snippets)
   - React code snippets
   - Install: Search "ES7+ React" in VS Code Extensions

4. **Prettier** (esbenp.prettier-vscode)
   - Code formatter
   - Install: Search "Prettier" in VS Code Extensions

5. **REST Client** (humao.rest-client)
   - Test API endpoints directly in VS Code
   - Install: Search "REST Client" in VS Code Extensions

## VS Code Settings

Create `.vscode/settings.json` in the workspace root:

```json
{
  "python.linting.pylintEnabled": true,
  "python.linting.pylintPath": "pylint",
  "python.formatting.provider": "black",
  "python.defaultInterpreterPath": "${workspaceFolder}/backend/venv/bin/python",
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "ms-python.python",
    "editor.formatOnSave": true
  },
  "python.envFile": "${workspaceFolder}/backend/.env"
}
```

## VS Code Tasks

Create `.vscode/tasks.json` to run project commands:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start Backend",
      "type": "shell",
      "command": "cd backend && venv\\Scripts\\activate && python main.py",
      "group": {
        "kind": "build",
        "isDefault": false
      },
      "presentation": {
        "echo": true,
        "reveal": "always"
      }
    },
    {
      "label": "Start Frontend",
      "type": "shell",
      "command": "cd frontend && npm start",
      "group": {
        "kind": "build",
        "isDefault": false
      },
      "presentation": {
        "echo": true,
        "reveal": "always"
      }
    }
  ]
}
```

Then run with `Ctrl+Shift+B`.

## Debugging

### Debug Python Backend

Create `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: FastAPI",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": [
        "main:app",
        "--reload",
        "--port",
        "8000"
      ],
      "jinja": true,
      "cwd": "${workspaceFolder}/backend",
      "env": {
        "PYTHONPATH": "${workspaceFolder}/backend"
      }
    }
  ]
}
```

Press F5 to start debugging.

## File Structure in VS Code

For better organization, use VS Code's sidebar filters:

1. **Exclude folders** you don't need:
   - `node_modules/`
   - `venv/`
   - `__pycache__/`
   - `.git/`

2. **Use workspaces** for better organization:
   - File → Add Folder to Workspace
   - Add both `frontend` and `backend` folders

## Useful VS Code Shortcuts

| Action | Shortcut |
|--------|----------|
| Open Terminal | Ctrl+` |
| Run Task | Ctrl+Shift+B |
| Debug | F5 |
| Format Code | Shift+Alt+F |
| Go to File | Ctrl+P |
| Go to Definition | F12 |
| Find References | Shift+F12 |
| Rename Symbol | F2 |

## Testing APIs with REST Client

Create a file `test.http`:

```http
### Analyze Image
POST http://localhost:8000/api/analyze
Content-Type: multipart/form-data; boundary=----FormBoundary

------FormBoundary
Content-Disposition: form-data; name="file"; filename="test.jpg"
Content-Type: image/jpeg

< ./test_image.jpg
------FormBoundary--

### Get Health Status
GET http://localhost:8000/api/health

### Get Model Info
GET http://localhost:8000/api/model-info
```

Right-click and "Send Request" to test endpoints.

## Integrated Terminal Setup

The terminal automatically opens to the workspace root. To start development:

```bash
# Terminal 1: Start Backend
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
python main.py

# Terminal 2: Start Frontend
cd frontend
npm install
npm start
```

## Keyboard Shortcuts Summary

- **Debug**: F5
- **Step Over**: F10
- **Step Into**: F11
- **Continue**: F5
- **Breakpoint**: Ctrl+F11
