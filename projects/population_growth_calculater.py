population = 380123456
seconds_in_year = 365 * 24 * 60 * 60

births = seconds_in_year // 6
deaths = seconds_in_year // 12
immigrants = seconds_in_year // 40

annual_growth = births - deaths + immigrants

year_1 = population + annual_growth
year_2 = population + annual_growth * 2
year_3 = population + annual_growth * 3

print("Year 1:", year_1)
print("Year 2:", year_2)
print("Year 3:", year_3)