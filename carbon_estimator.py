#The function of transport_emissions calculates the estimated annual carbon emissions released as a result of transportation
#This is done by multiplying the average weekly miles driven, number of weeks in a year, and the average kg of CO2 emitted by driving
def transport_emissions():
    user_miles = float(input("Enter how many miles on average you drive a week: "))
    total_transport = 52 * 0.404 * user_miles
    return total_transport
    
#The function of energy_emissions calculates the estimated annual carbon emissions released as a result of electricity usage
#This is done by multiplying the average monthly use of electricity, number of months in a year, and the average kg of CO2 emitted for electricity usage
def energy_emissions():
    user_energy = float(input("Enter how much electricity(kWh) you use on average a month: "))
    total_energy = 12 * 0.385 * user_energy
    return total_energy 

#The fuction of total_emissions calculates the estimated total of carbon emissions
#The sum is calculated by adding the estimated emissions through transportation and emissions through electricity usage
def total_emissions(transport, energy):
    return transport + energy 
    
#This function prints out a summary of all the findings previously calculated
#This includes a failsafe in case the total emissions was 0
#The function ultimately prints out the total estimated annual carbon footprint, the percentage breakdown of both categories, and which category makes up a majority of their carbon footprint
def print_summary(total, transport, energy):
    if total == 0:
        print("No emissions recorded.")
    else:
        percent_energy = (energy/total) * 100
        percent_transport = (transport/total) * 100
        print(f"Your estimated annual carbon footprint is {total:.2f} kg CO2.")
        print(f"Electricity usage makes up {percent_energy:.2f}% of your carbon footprint.")
        print(f"Transportation makes up {percent_transport:.2f}% of your carbon footprint.")
        if energy > transport:
            print("Electricity usage makes up the majority of your carbon footprint.")
        else:
            print("Transportation makes up the majority of your carbon footprint.")

#Below is the main function which runs all of the other functions and their parameters
#This is also within a loop which allows the user to recalculate their carbon footprint using other measurements
while True:
    transport = transport_emissions()
    energy = energy_emissions()
    total = total_emissions(transport, energy)
    print_summary(total, transport, energy)
    run_again = input("Would you like to calculate your carbon footprint once more? (Yes/No): ")
    if run_again.lower() != "yes":
        break

