# CLAUDE.md - Trade Coach App

## Project Overview

Trade Coach is a FastAPI-based application that provides coaching and evaluation for options trades. It's designed to connect to brokerage APIs (e.g., Tastytrade) and provide risk metrics and coaching advice for trading positions.

## Architecture

### Technology Stack
- **Backend**: Python with FastAPI
- **Data Validation**: Pydantic models
- **Integration**: OpenAI Plugin format (GPT-4 compatible)

### Project Structure
```
trade-coach-app/
├── main.py          # FastAPI application with endpoints
├── openai.yaml      # OpenAI plugin configuration
└── CLAUDE.md        # This file
```

## API Endpoints

### POST /evaluate_positions
Evaluates option positions and returns coaching advice.

**Request Body**:
```json
{
  "positions": [
    {
      "symbol": "AAPL",
      "quantity": 10,
      "price": 150.0
    }
  ]
}
```

**Response**:
```json
{
  "evaluation": "You have a net quantity of 10 across 1 positions."
}
```

## Development Commands

### Running the Application
```bash
# Install dependencies (if not already installed)
pip install fastapi pydantic uvicorn

# Run the development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Testing the API
```bash
# Test the evaluate_positions endpoint
curl -X POST http://localhost:8000/evaluate_positions \
  -H "Content-Type: application/json" \
  -d '{"positions": [{"symbol": "AAPL", "quantity": 10, "price": 150.0}]}'
```

## Code Conventions

### Pydantic Models
- All request/response models are defined as Pydantic `BaseModel` classes
- Models are defined at the top of `main.py`
- Use type hints for all model fields

### Endpoint Patterns
- Use async functions for endpoints
- Specify `response_model` in decorator for type safety
- Return dictionaries that match the response model structure

### Naming Conventions
- Snake_case for function and variable names
- PascalCase for class names
- Descriptive names for models (e.g., `EvaluateRequest`, `EvaluateResponse`)

## OpenAI Plugin Configuration

The `openai.yaml` file configures this app as an OpenAI plugin:
- **Base URL**: `http://localhost:8000`
- **Timeout**: 30 seconds
- **Supported Headers**: `Authorization`, `X-Api-Key`
- **Available Tools**: `evaluate_positions`

## Future Development Considerations

When extending this application, consider:

1. **Adding Dependencies**: Create a `requirements.txt` file:
   ```
   fastapi
   pydantic
   uvicorn
   ```

2. **Environment Variables**: Use python-dotenv for configuration
3. **Brokerage Integration**: Add actual API connections to Tastytrade or other brokers
4. **Risk Metrics**: Expand evaluation to include Greeks, P&L calculations, and position sizing advice
5. **Testing**: Add pytest with httpx for API testing

## Git Workflow

- Commit messages should be descriptive of changes
- Current development branch: `claude/claude-md-mi6kfrp5geag3fr2-01UgMMtpNWDKHeTJcBYFMf1a`
- Push changes with: `git push -u origin <branch-name>`

## Important Notes for AI Assistants

1. **Type Safety**: Always use Pydantic models for request/response validation
2. **Async Endpoints**: Use `async def` for FastAPI endpoints
3. **Documentation**: FastAPI auto-generates OpenAPI docs at `/docs`
4. **Error Handling**: Consider adding HTTPException for error cases
5. **CORS**: May need to add CORS middleware for frontend integration
