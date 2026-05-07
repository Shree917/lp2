print("====== Medical Expert System ======")

fever = input("Do you have fever? (yes/no): ")
cough = input("Do you have cough? (yes/no): ")
headache = input("Do you have headache? (yes/no): ")

print("\nDiagnosis Result:")

if fever == "yes" and cough == "yes":
    print("You may have Flu or Viral Infection.")

elif fever == "yes" and headache == "yes":
    print("You may have Migraine or Fever.")

elif cough == "yes":
    print("You may have Cold or Throat Infection.")

else:
    print("You seem healthy.")