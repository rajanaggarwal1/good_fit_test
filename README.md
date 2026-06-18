For this test, I approached the problem as a simple load-matching system and implemented the logic in Python instead of selecting loads manually.

**First, I used the conversation provided in the spreadsheet to extract the driver's details such as current location, home base, trailer type, weight capacity, and minimum acceptable rate per mile. These details became the constraints used throughout the process.

**Next, I read the available loads from the Loads sheet and filtered out loads that did not match the driver's equipment, exceeded the weight limit, or contained missing information. I preferred to exclude incomplete rows rather than make assumptions.

**For each valid load, I calculated the total distance traveled, which included the distance from the driver's current location to the pickup point, the loaded trip distance, and the distance from the delivery location back to the driver's home base. Since latitude and longitude values were provided, I used the Haversine formula to calculate these distances.

**I then calculated the effective rate per mile by dividing the load price by the total miles traveled. Finally, I ranked all eligible loads based on this value and selected the top three recommendations.

This approach allows the load selection process to be automated and makes it easier to recommend the most suitable loads for a driver.
