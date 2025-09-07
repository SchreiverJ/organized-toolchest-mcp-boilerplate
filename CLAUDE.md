# MCP Server Template - Claude Context

This document provides essential context for Claude AI assistants working with this MCP server template.

## 📋 Project Overview

**Purpose**: A basic template for creating Model Context Protocol (MCP) servers using FastMCP.

**Status**: ✅ **TEMPLATE READY** - Clean boilerplate for building custom MCP servers.

## 🏗️ Architecture

```
mcp-server-template/
├── mcp_server/
│   ├── __init__.py
│   └── server.py                        # Main MCP server with example tools
├── README.md                            # Project documentation
└── pyproject.toml                       # Package configuration
```

## 🔧 Core Components

### MCP Server (`server.py`)
**Status: ✅ TEMPLATE READY**

**Available Tools:**
1. `hello_world` - Simple greeting tool with optional name parameter
2. `echo` - Echo back a message with logging

## 🔬 Development Guidelines

### Code Architecture
- **Type hints**: Use Annotated types with Field descriptions
- **Error handling**: Implement appropriate error handling for your use case
- **Logging**: Basic logging setup included
- **FastMCP**: Uses the FastMCP framework for easy MCP server development

### Adding New Tools
1. **Use @mcp.tool() decorator**: Decorate your async functions
2. **Add proper type hints**: Use Annotated[type, Field(description="...")] for parameters
3. **Include docstrings**: Provide clear descriptions of what your tools do
4. **Handle errors gracefully**: Add appropriate error handling

### Configuration
- **Server name**: Change "my-mcp-server" to your preferred name
- **Dependencies**: Add required packages to pyproject.toml
- **Environment variables**: Add any needed configuration options

## 🔗 Key Dependencies

```toml
# Core functionality
mcp = ">=1.0.0"               # Model Context Protocol server
```

## 💡 Key Insights for Development

1. **Start simple**: Begin with basic tools and expand functionality gradually
2. **Use FastMCP**: Leverage the FastMCP framework for easier development
3. **Type safety**: Always use proper type hints and Field descriptions
4. **Documentation**: Keep your tool descriptions clear and helpful

## 🎯 Project Status

**Current State: ✅ TEMPLATE READY**

Basic template functionality is working:
- ✅ FastMCP server setup complete
- ✅ Example tools provided (hello_world, echo)
- ✅ Proper project structure
- ✅ Documentation and configuration examples
- ✅ Ready for customization and expansion

This template provides a solid foundation for building custom MCP servers with FastMCP.