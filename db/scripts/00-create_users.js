const dbName = process.env.MONGO_DB_NAME || "orgvehro";
db = db.getSiblingDB(dbName);

db.createUser({
  user: process.env.MONGO_DB_READ_USERNAME,
  pwd: process.env.MONGO_DB_READ_PASSWORD,
  roles: [{ role: "read", db: dbName }],
});

db.createUser({
  user: process.env.MONGO_DB_READWRITE_USERNAME || "Writer",
  pwd: process.env.MONGO_DB_READWRITE_PASSWORD,
  roles: [{ role: "readWrite", db: dbName }],
});
