from sqlalchemy import create_engine, Table, Column, Integer, Float, String, MetaData
#Creates connection with DB, defines table, denifes column, 3 data types, info about table structur


# Engine - db connection
engine = create_engine('sqlite:///database.db', echo=True) #create db file and includes all SQL queries
conn = engine.connect() #db connection
meta = MetaData() #keeps info about the tables, helps to create tables


# Table stations
stations = Table(
    'stations', meta,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('station', String),
    Column('latitude', Float),
    Column('longitude', Float),
    Column('elevation', Float),
    Column('name', String),
    Column('country', String),
    Column('state', String),
)


# Table measures
measures = Table(
    'measures', meta,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('station', String),
    Column('date', String),
    Column('precip', Float),
    Column('tobs', Float),
)

# Create tables in db (overwrite if exists)
meta.create_all(engine)

print(engine.table_names())

#Adding data
#Stations
stations_data = [
    {
        'station': 'USC00519397',
        'latitude': 21.2716,
        'longitude': -157.8168,
        'elevation': 3.0,
        'name': 'WAIKIKI 717.2, HI US',
        'country': 'US',
        'state': 'HI'
    },
    {
        'station': 'USC00513117',
        'latitude': 21.4234,
        'longitude': -157.8015,
        'elevation': 14.6,
        'name': 'KANEOHE 838.1, HI US',
        'country': 'US',
        'state': 'HI'
    },
]

#Data insert query - conn.insert(), process request - conn.execute(...)
conn.execute(stations.insert(), stations_data)
print("Stations inserted.")

#Measures
measures_data = [
    {
        'station': 'USC00519397',
        'date': '2010-01-01',
        'precip': 0.08,
        'tobs': 65.0
    },
    {
        'station': 'USC00519397',
        'date': '2010-01-02',
        'precip': 0.00,
        'tobs': 63.0
    },
    {
        'station': 'USC00513117',
        'date': '2010-01-01',
        'precip': 0.21,
        'tobs': 67.0
    },
]

conn.execute(measures.insert(), measures_data)
print("Measures inserted.")

#Results extraction
results = conn.execute("SELECT * FROM stations LIMIT 5").fetchall()
print(results) #tuple

#Filtering
results2 = conn.execute("""SELECT * FROM measures WHERE station = 'USC00519397'""").fetchall()
print(results2)