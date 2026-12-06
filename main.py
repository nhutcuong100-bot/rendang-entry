import os

TEXT = (
    "RENDANG SAPI - Minangkabau Beef Rendang (Serves 4; ~3 hrs, mostly hands-off)\n\n"
    "Ingredients: 800 g beef chuck in 4 cm cubes; 500 ml coconut milk; 3 tbsp oil; "
    "2 bruised lemongrass stalks; 3 kaffir lime leaves; 2 tsp tamarind paste; 1 tbsp palm sugar; salt.\n"
    "Fresh spice paste: 8 soaked dried chillies; 6 shallots; 4 garlic cloves; "
    "3 cm each galangal and ginger, 2 cm turmeric; 1 tsp coriander seeds; 1/2 tsp cumin.\n\n"
    "Method: 1. Fry the paste in oil in a heavy pot over medium heat, 5 minutes, until fragrant. "
    "2. Add beef, lemongrass and lime leaves; stir to coat. "
    "3. Add coconut milk, tamarind and palm sugar; boil, then simmer on low. "
    "4. Simmer uncovered 2.5 hours, stirring every 20 minutes, until the oil separates, dark and glossy. "
    "5. Simmer 15 minutes more until the sauce clings to the meat and it shreds with a fork. Serve over steamed rice.\n\n"
    "The beef turns meltingly tender in toasted coconut and warm chilli heat; the sauce is dark, oily and intensely savoury."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
