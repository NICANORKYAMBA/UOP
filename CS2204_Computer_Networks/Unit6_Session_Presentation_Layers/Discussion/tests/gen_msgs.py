import json, random, os, sys
random.seed(7)
users=["amina","brian","chloe","david","esther","farid","grace","hassan"]
words=("hey are we still meeting at the library tomorrow I will bring the notes for networks "
       "did you finish the assignment yet the deadline is sunday night can you send me the link "
       "thanks see you later ok sounds good running late traffic is bad today").split()
os.makedirs(sys.argv[1], exist_ok=True)
for i in range(1100):
    m={"type":"chat_message","version":1,"msg_id":f"{random.getrandbits(64):016x}",
       "from":random.choice(users),"to":random.choice(users),
       "sent_at":f"2026-12-{random.randint(10,20)}T{random.randint(0,23):02d}:{random.randint(0,59):02d}:00Z",
       "body":" ".join(random.choice(words) for _ in range(random.randint(4,14)))}
    open(f"{sys.argv[1]}/m{i:04d}.json","w").write(json.dumps(m))
