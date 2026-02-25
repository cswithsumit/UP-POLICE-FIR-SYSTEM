import sqlite3

# 1. डेटाबेस बनाना (यह पुलिस स्टेशन का रजिस्टर है)
conn = sqlite3.connect('police_station.db')
cursor = conn.cursor()

# 2. टेबल बनाना (Primary Key के साथ, जो हमने कल डिस्कस किया था)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS fir_records (
        fir_no INTEGER PRIMARY KEY AUTOINCREMENT,
        criminal_name TEXT,
        crime_type TEXT,
        status TEXT
    )
''')
conn.commit()

# 3. नई FIR दर्ज करने का फंक्शन
def add_fir(name, crime):
    cursor.execute("INSERT INTO fir_records (criminal_name, crime_type, status) VALUES (?, ?, 'Pending')", (name, crime))
    conn.commit()
    print(f"\n✅ जय हिन्द! {name} के खिलाफ FIR सफलता से दर्ज हो गई है।")

# 4. सारी FIR देखने का फंक्शन
def view_fir():
    cursor.execute("SELECT * FROM fir_records")
    records = cursor.fetchall()
    print("\n--- 🚨 UP POLICE FIR RECORDS 🚨 ---")
    print("FIR No | Criminal Name | Crime | Status")
    print("---------------------------------------")
    for row in records:
        print(f"  {row[0]}    | {row[1]} | {row[2]} | {row[3]}")
    print("---------------------------------------\n")

# 5. असली सॉफ्टवेयर लूप (Main Menu)
while True:
    print("\n=== UP POLICE FIR SYSTEM ===")
    print("1. नई FIR दर्ज करें")
    print("2. सारी FIR का रिकॉर्ड देखें")
    print("3. सिस्टम बंद करें (Exit)")
    
    choice = input("अपनी चॉइस बताइये (1/2/3): ")

    if choice == '1':
        name = input("अपराधी का नाम बताइये: ")
        crime = input("अपराध क्या किया है (जैसे चोरी, धोखा): ")
        add_fir(name, crime)
    elif choice == '2':
        view_fir()
    elif choice == '3':
        print("\nसिस्टम बंद हो रहा है... जय हिन्द! 🇮🇳")
        break
    else:
        print("\n❌ गलत बटन दबा दिया भाई! 1, 2 या 3 दबाओ।")
