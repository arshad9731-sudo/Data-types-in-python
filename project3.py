# Congratulations Program with Filters + Special Medal Messages

name = input("Enter a name: ")
achievement = input("Enter an achievement: ").lower()  # lowercase for easy checks

# Words to filter out
filters = ["medal", "certificate", "award", "trophy", "silver", "gold", "bronze", "in"]

# Special case: medals
if "bronze" in achievement or "silver" in achievement or "medal" in achievement:
    message = "Great job " + name + "! You did good, but next time you can do it even better."
else:
    # Remove unwanted words
    for word in filters:
        achievement = achievement.replace(word, "").strip()

    # Capitalize nicely
    achievement = achievement.title()

    # Default congratulations
    message = "Congratulations " + name + "!\nYou did great in " + achievement + "."

print(message)
