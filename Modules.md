# Structure

Тут вы можете изучить структуру 


### src/
- [[api|api/]] - package, contains all for api layer
	- [[routers|routers/]] - package, contains api routers
		- [[webhook]]
- [[app/app/]]
	- [[config]]
	- [[contextmanager]]
- [[bot|bot/]]
	- [[messages|messages/]]
		- locales/
		- [[localizations]]
		- [[messages]]
	- [[routers|routers/]]
		- [[commands]]
- [[database/]]
	- sqlalchemy/
		- [[base]]
		- sqlite
		- pgsql
- [[loggers|logges/]]
	- [[modules/loggers/config|config]]
	- [[handlers]]
	- formats
- [[models|models/]]
	- [[positions]]
	- [[modules/models/queues|queues]]
	- [[modules/models/users|users]]
- [[repositories|repositories/]]
	- [[modules/repositories/queues|queues]]
	- [[modules/repositories/users|users]]
- [[schemas|schemas/]]
	- [[modules/schemas/queues|queues]]
	- [[modules/schemas/users|users]]
- [[services|services/]]
	- [[modules/services/queues|queues]]
	- [[modules/services/users|users]]
- [[utils|utils/]]
	- [[abstract|abstract/]]
		- [[http_client]]
		- [[repository]]
		- [[service]]
		- [[unit_of_work]]
	- [[mixins|mixins/]]
		- [[singletone]]
		- [[sqlaichemy]]
	- [[imports]]
	- [[settings]]
# api.dependencies

# api.routers

[[routers]]
# app

# app.app





# bot

# bot.bot





# bot.routers

# database



# database.sqlalchemy.pgsql

# database.sqlalchemy.sqlite

# database.sqlalchemy

# loggers



# loggers.formats


# models






# repositories




# schemas




# services



# utils


Структура папок
Серийный номер тома: 0000006C 72E6:5E42
C:\USERS\REDMI\DESKTOP\PROJECTS\QUEUEQUEEN\SRC
├───api
│   ├───routers
│   │   └───__pycache__
│   └───__pycache__
├───app
│   └───__pycache__
├───bot
│   ├───messages
│   │   ├───locales
│   │   └───__pycache__
│   ├───routers
│   │   └───__pycache__
│   └───__pycache__
├───database
│   ├───sqlalchemy
│   │   └───__pycache__
│   └───__pycache__
├───loggers
│   └───__pycache__
├───migrations
│   ├───versions
│   │   └───__pycache__
│   └───__pycache__
├───models
│   └───__pycache__
├───repositories
│   └───__pycache__
├───schemas
│   └───__pycache__
├───services
│   └───__pycache__
├───units_of_work
│   └───__pycache__
├───utils
│   ├───abstract
│   │   └───__pycache__
│   ├───mixins
│   │   └───__pycache__
│   └───__pycache__
└───__pycache__
