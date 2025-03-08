# Project Architecture Overview

This document provides an overview of the project's architecture, which is structured following the principles of [Onion Architecture](https://tproger.ru/articles/onion-architecture-251413). This approach emphasizes a modular and loosely-coupled design, ensuring that the core business logic remains isolated and easily maintainable.

## Layers of the Architecture

The application is organized into three primary layers:

1. **API Layer** ([api](modules/api))
    
    - This layer is responsible for handling incoming HTTP requests and returning responses.
    - Defines the application's endpoints and integrates with the underlying services.
2. **Services Layer** ([services](modules/services))
    
    - Contains the business logic and processes incoming requests.
    - Acts as an intermediary between the API layer and the data access layer, ensuring that business rules are applied correctly.
3. **Repositories Layer** ([repositories](modules/repositories))
    
    - Manages interactions with the database using Object-Relational Mapping (ORM).
    - Prepares and processes data, ensuring that the services layer receives the necessary information in the correct format.

## Services

The [services](nodules/services) layer plays a crucial role in the architecture, acting as the primary executor of business logic. It abstracts database operations by utilizing [repositories](nodules/repositories) and maintains consistency by processing all interactions between API endpoints and data storage.

### Key Principles of the Service Layer:

- Services should **only accept and return** validated data models ([schemas](nodules/schemas)) to maintain data integrity.
- Services should operate within a **unit of work** ([UoW](units_of_work)), ensuring that transactions are handled safely and efficiently.
- Dependency injection should be used to provide services with instances of repositories or other required components.
- Services should contain minimal business logic and delegate complex processing to helper functions or domain-specific utilities.

Using a well-structured services layer improves maintainability and testability, allowing for better separation of concerns within the application.

## Data Validation with Pydantic

To ensure data integrity, both incoming requests and outgoing responses are validated using [Pydantic](https://pydantic.dev/). Pydantic models, defined in the [`schemas`](nodules/schemas) package, serve as the contract between the API and services layers. This practice minimizes unexpected runtime issues by enforcing data consistency.

## Units of Work (UoW)

A crucial component of the architecture is the concept of [Units of Work](units_of_work). A Unit of Work encapsulates all the repositories required for a particular business transaction. It provides an asynchronous context manager to handle database transactions, ensuring that operations are executed atomically.

It is considered best practice to create and utilize various UoW classes, each inheriting from the base [`UnitOfWork`](modules/units_of_work/unit_of_work.md#`UnitOfWork`_Objects) class. These classes differ based on the set of initialized repositories they contain, allowing for optimized resource utilization by avoiding unnecessary repository initialization. Detailed implementation guidelines can be found [here](units_of_work).

Services always receive a UoW instance as an argument. Therefore, injecting dependencies into the router endpoints is recommended. Within service methods, repositories are accessed through the UoW, promoting a clear separation of concerns and enhancing testability.

## Repositories

Each repository is associated with a specific [ORM model](models) and its related child models. When creating a custom repository, it is essential to override the `model` attribute of the [`BaseRepo`](database/sqlalchemy/base#SQLAlchemyRepository_Objects) class to ensure proper functionality.

## Application Settings

The application's behavior is influenced by environment variables, which are defined using the [`Settings`](utils/settings#Settings_Objects) class. It is important to distinguish this class from the similarly named [`Settings`](app/config#`Settings`_Objects) class used for configuring the [FastAPI](https://fastapi.tiangolo.com/) application.

## Application Lifespan

The application defines a [`lifespan`](app/contextmanager#`lifespan`) that specifies actions to be performed [before startup](app/contextmanager#startup) and [after shutdown](app/contextmanager#shutdown). This mechanism ensures that necessary resources are initialized and properly disposed of during the application's lifecycle.

## Logging

Logging configurations are managed within the [config](loggers/config) file of the [`loggers`](loggers) package. Proper logging is essential for monitoring application behavior and diagnosing issues.

## API Routers

The [`api`](api) package contains [routers](api/routers) that define the application's endpoints. To add a new router, create a module within the [`routers`](api/routers) package and define a `router` variable of type [APIRouter](https://fastapi.tiangolo.com/tutorial/bigger-applications/#apirouter) within it. This approach aligns with RESTful principles and promotes organized code structure.

Following best practices, it is advisable to create consistently named modules across the following packages for each router:

- [`routers`](routers)
- [`schemas`](schemas)
- [`units_of_work`](units_of_work)
- [`services`](services)
- [`models`](models)
- [`repositories`](repositories)

This consistency enhances maintainability and readability.

## Utilities

Miscellaneous utility classes and functions, such as API clients, S3 clients, [mixins](utils/mixins), [enums](utils/enums), and [abstract classes](utils/abstract), are defined in the [`utils`](utils) package. This organization centralizes shared components, promoting code reuse.

The entire architecture is designed for asynchronous operation. In scenarios where certain operations cannot be performed asynchronously, the [`tasks`](tasks) package is utilized. This package includes:

- [Celery](https://docs.celeryq.dev/en/stable/getting-started/introduction.html) tasks
- [FastAPI](https://fastapi.tiangolo.com/) [background tasks](https://fastapi.tiangolo.com/reference/background/)
- Execution in asyncio's parallel pool
- Other methods for handling synchronous tasks within an asynchronous context

By adhering to this architectural design, the project ensures a scalable, maintainable, and efficient codebase that aligns with industry best practices.

## Bot Overview

This project includes a Telegram bot implemented using the [`bot`](nodules/bot) package. The bot interacts with users via Telegram and processes incoming messages and commands. Communication between Telegram and the bot is handled through a webhook mechanism, where incoming updates are forwarded to the application's API. For a more detailed overview of the bot's functionality, refer to the [bot module documentation](nodules/bot).