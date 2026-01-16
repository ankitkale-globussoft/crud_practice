engine = create_engine("mysql://user:pwd@localhost/college",echo = True)
-> echo = True hai mtlb har sql query ko console me print karega

dialect[+driver]://user:password@host/dbname
-> dialect mtlb kis type/tarah ka db (sql, postgrase etc); driver is library which helps in connection with that db

Some important methods of Engine class are −
connect() -> setup connection with enine
execute() -> run sql query
begin() -> new transection
dispose() -> close engine
driver() -> Driver name of the Dialect in use by the Engine
table_names() -> table ka naam
transaction() -> multiple db operations ek sath kar sakte hai
 
Executing Expression
MetaData() -> metadata is schema of db containing info like columns etc

when we use class baseed table create there we inheri baseclass

alias -> used to assign a diff refrence name to the table
