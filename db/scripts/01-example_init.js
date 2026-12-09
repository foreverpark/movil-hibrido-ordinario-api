const dbName = "orgvehro";
db = db.getSiblingDB(dbName);

const HASHED_PASSWORD = "$2b$12$pQ5t7VxEde0syj6Pb3ayIeK6i6U0uXKK1eZngEPa/wL6ToZf/zWQm";
const now = new Date();

const toDBRef = (collection, id) => ({
  $ref: collection,
  $id: id,
});

db.User.createIndex({ email: 1 }, { unique: true });
db.members.createIndex({ mainEmail: 1 }, { unique: true });
db.members.createIndex({ secondaryEmail: 1 }, { unique: true, sparse: true });
db.members.createIndex({ "organization.$id": 1, "user.$id": 1 }, { unique: true });
db.teams.createIndex({ updated_at: 1 });

const firstNames = [
  "Angel", "Andres", "Jon", "Clark", "Mario",
  "Luis", "Amogus", "Andrew", "Marius", "Efren",
  "Kevin", "Paco", "Alex", "Camole", "Jon",
  "Andre", "Raf", "Mango", "Luigi", "Cube"
];

const lastNames = [
  "Rosado", "Saldana", "Espinosa", "Yuting", "Mario",
  "Mejia", "Jon", "Obama", "Marum", "Rosado",
  "Vicente", "Lopez", "Sanchez", "Quintal", "Jonjon",
  "Zacarias", "Estrada", "Espinosa", "Mario", "Yang"
];

const users = [];
for (let i = 0; i < 20; i++) {
  const userId = new ObjectId();
  const fName = firstNames[i];
  const lName = lastNames[i];
  const email = `${fName.toLowerCase()}.${lName.toLowerCase()}@orgvehro.com`;

  users.push({
    _id: userId,
    email: email,
    first_name: fName,
    last_name: lName,
    password: HASHED_PASSWORD,
    disabled: false,
    email_confirmed_at: now,
  });
}

db.User.insertMany(users);

const org1Id = new ObjectId();
const org2Id = new ObjectId();

const organizations = [
  {
    _id: org1Id,
    name: "WorkPal",
    admins: [toDBRef("User", users[0]._id)], // Alice Anderson
    active: true,
  },
  {
    _id: org2Id,
    name: "KukulQuest",
    admins: [toDBRef("User", users[10]._id)], // Kevin King
    active: true,
  },
];

db.organizations.insertMany(organizations);

const org1Teams = [
  { _id: new ObjectId(), name: "User experience", description: "App design..", created_at: now, updated_at: now, startDate: now, endDate: null, active: true },
  { _id: new ObjectId(), name: "Development", description: "Development.", created_at: now, updated_at: now, startDate: now, endDate: null, active: true },
  { _id: new ObjectId(), name: "Company Operations", description: "HR, etc.", created_at: now, updated_at: now, startDate: now, endDate: null, active: true },
];

const org2Teams = [
  { _id: new ObjectId(), name: "Game Design", description: "Diseño de KukulQuest.", created_at: now, updated_at: now, startDate: now, endDate: null, active: true },
  { _id: new ObjectId(), name: "Development", description: "Desarrollo de KukulQuest.", created_at: now, updated_at: now, startDate: now, endDate: null, active: true },
  { _id: new ObjectId(), name: "Distribution", description: "Distribución de KukulQuest", created_at: now, updated_at: now, startDate: now, endDate: null, active: true },
];

db.teams.insertMany([...org1Teams, ...org2Teams]);

const titles = [
  "Lead of UX", "UX Specialist", "Motion Artist", "Software Engineer", "Product Manager",
  "Optimization Specialist", "People Manager", "DevOps Engineer", "Data Analyst", "Operations Specialist"
];

const members = [];

const buildOrgMembers = (orgId, orgUsers, teamsList, orgDomain) => {
  const managerMemberId = new ObjectId();

  orgUsers.forEach((u, idx) => {
    const isManager = idx === 0;
    const memberId = isManager ? managerMemberId : new ObjectId();
    const assignedTeam = teamsList[idx % teamsList.length];

    members.push({
      _id: memberId,
      user: toDBRef("User", u._id),
      organization: toDBRef("organizations", orgId),
      firstName: u.first_name,
      middleName: null,
      lastName: u.last_name,
      preferredFirstName: u.first_name,
      preferredLastName: u.last_name,
      title: titles[idx],
      mainEmail: `${u.first_name.toLowerCase()}.${u.last_name.toLowerCase()}@${orgDomain}`,
      secondaryEmail: u.email,
      created_at: now,
      updated_at: now,
      commencementDate: now,
      endDate: null,
      contractStartDate: now,
      contractEndDate: null,
      payRate: 60000 + idx * 5000,
      payFrequency: "Annual",
      employmentType: "Full-Time",
      arrangementType: idx % 2 === 0 ? "Remote" : "Hybrid",
      team: toDBRef("teams", assignedTeam._id),
      manager: isManager ? null : toDBRef("members", managerMemberId),
      active: true,
    });
  });
};

buildOrgMembers(org1Id, users.slice(0, 10), org1Teams, "workpal.net");
buildOrgMembers(org2Id, users.slice(10, 20), org2Teams, "kukulquest.xyz");

db.members.insertMany(members);

print("Successful.");
