# Installation Guide

## Prerequisites

Before installing the project, ensure you have the following dependencies installed:

- **Python** (version >= 3.12)
- **Git**
- **Virtual Environment** (optional but recommended)
- **Docker** (if using containerized databases or services)

## Cloning the Repository

```sh
# Clone the project repository
git clone https://github.com/Czertilla/QueueQueen.git

# Navigate to the project directory
cd QueueQueen
```

## Setting Up a Virtual Environment (Recommended)

```sh
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
```
```sh
# On Windows
.venv\Scripts\activate
```
```sh
# On macOS/Linux
source venv/bin/activate
```

## Installing Dependencies

```sh
pip install -r requirements.txt
```

If your project uses development dependencies, install them as well:

```sh
pip install -r requirements-dev.txt
```

## Configuring Environment Variables

Create an `.env` file in the project root and configure necessary environment variables:

```sh
cp .env-exmpl .env
```

Edit the `.env` file and set the appropriate values for your environment. See [settings](modules/utils/settings) to read the description of each variable

## Database Setup

If your project uses a database, ensure it is set up properly:

```sh
# Run migrations (if using Alembic or similar tool)
alembic upgrade head
```

## Running the Project

## Using webhook via `FastAPI`

### With localhost

```sh
main:app --reload --host localhost --port 8080 --log-config src/loggers/config.json
```

### With docker

```sh
docker-compose up
```

## Using longpolling

```sh
tests/bot/polling.py
```

## Running Tests

To verify everything is working correctly, run the tests:

```sh
pytest
```

## Additional Notes

- Refer to the [Configuration Guide](Configuration) for advanced settings.
- Follow [Best Practices](CONTRIBUTING) when making modifications.
- If you encounter issues, check the [Troubleshooting](Troubleshooting) section.