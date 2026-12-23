name = input("Enter your Full Name:").strip()
print("first character:", name[0])
print("Last Character:",name[-1])
print("Total characters;",len(name))
print("reversed:",name[::-1])
username= name.lower().replace(" ", "_")+ "_dev"
print(f"Your username:{username}")
