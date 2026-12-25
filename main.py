import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I didn't eat the mince pie — I was stress-testing it for poison, and the test required a second slice to confirm.")
