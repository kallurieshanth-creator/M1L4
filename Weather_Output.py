temperature = int(input("Enter's today's temperature in Celsius:  "))
# PART 2: Decide whether to wear a jacket or t-shirt

# Use an if condition to check whether the temperature is below 20.

if temperature < 20 : 

# If the condition is True, store the appropriate clothing choice.

    outfit = "jacket"

# Display a message indicating that the weather is cold.

    print("the weather is cold and is below 20 degrees celcius")

    # Display the selected outfit.

    print("Wear a", "Jacket")

else:

# If the condition is False, store the alternative clothing choice.

    outfit = "t-shirt"

# Display a message indicating that the weather is warm.

    print("the weather is warm and is abover 20 degrees celcius")

# Display the selected outfit.

    print("Wear a", "t-shirt")
# PART 3: Ask whether it is raining
# Ask the user to enter yes or no and store the response.
is_raining = input("is it raining yes or no?")
# PART 4: Check whether an umbrella is needed

# Use an if condition to check whether the user's response is yes.
if is_raining == " yes":
# Display a reminder to carry an umbrella.
    print("you need an umbrella")
# Get the wind speed
# Ask the user to enter wind speed in km/h.
# Convert the input into an integer
wind_speed = int(input("wind_speed = 30km/h"))
# PART 6: Decide whether a windbreaker is needed
# Check whether the wind speed is greater than 30 km/h.
if wind_speed < 30 :
# Store yes if a windbreaker is required.
 needs_windbreaker = "yes"
 # Display a message indicating that it is windy.
 print("it is windy")
 # Display the windbreaker recommendation along with the selected outfit.
 print("Wear a windbreaker over your", "jacket")
else:  
 # Store no if a windbreaker is not required.
 needs_windbreaker = "no"
 # Display a message indicating that it is calm.
 print("it is calm")
 # Inform the user that no windbreaker is needed.
 print("No windbreaker needed over your", "jacket")