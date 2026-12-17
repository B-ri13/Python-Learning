# Write a function that prints out nicely formatted information about a
# real estate advertisement. The information can vary for every advertisement, which
# is why your function should be able to take an arbitrary amount of
# keyword arguments, and display them all in a list form with some 
# introductory information.
#
#
#

# Define the real estate advertisement function
def real_estate(**kwargs):
    
    # Display the introductory information
    print("Real Estate Advertisement")
    print("-------------------------")
    print("Check out this amazing property!\n")
    
    # Loop through the property info
    for feature, value in kwargs.items():
        
        # Formant the feature name
        feature = feature.replace("_", " ").title()
        
        # Display the property info
        print(f"* {feature}: {value}")
        
        
# Call the function 
real_estate(
    property_type="Single Family Home",
    location="New Jersey",
    price="$450,000",
    bedrooms=4,
    bathrooms=3,
    square_feet=2500,
    garage="2 Cars",
    swimming_pool="Yes",
    basement="Finished"
)