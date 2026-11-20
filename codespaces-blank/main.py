import numpy as np
import pandas as pd
import openpyxl
import math
from pathlib import Path


###REMOVE ALL \n AND REPLACE WITH SPACES IN ALL HEADERS IF USING FOR ANYTHING OTHER THAN PNR, PREP, OR NEWDX


#    "42043",
#    "42003",
#    "42007",
#    "42049",
#    "42125",
#    "39049",
#    "39035",

#  "42043" : "Dauphin County (Harrisburg)""
#  "42003" : "Allegheny County (Pittsburgh)" 
#  "42007" : "Beaver County (Aliquippa)" 
#  "42049" : "Erie County (Erie)" 
#  "42125" : "Washington County (Washington)" 
#  "39049" : "Franklin County (Columbus)" 
#  "39035" : "Cuyahoga County (Cleveland)" 

county_IDs = {
"42043" : "Dauphin County (Harrisburg)",
"42003" : "Allegheny County (Pittsburgh)", 
"42007" : "Beaver County (Aliquippa)",
"42049" : "Erie County (Erie)", 
"42125" : "Washington County (Washington)", 
"39049" : "Franklin County (Columbus)", 
"39035" : "Cuyahoga County (Cleveland)" 
}

years = [
    2012, 
    2013, 
    2014, 
    2015, 
    2016, 
    2017, 
    2018, 
    2019, 
    2020, 
    2021, 
    2022, 
    2023, 
    2024, 
    2025
]
### Real Data ###
source_folder = Path("/workspaces/codespaces-blank/AIDSVu_Spreadsheets")

### Test Data ###
#source_folder = Path("/workspaces/codespaces-blank/Test_Folder")


pnr_files = list(source_folder.glob("PNR*.xlsx"))
prep_files = list(source_folder.glob("PrEP*.xlsx"))
newdx_files = list(source_folder.glob("NewDX*.xlsx"))



pnr_data = {}
prep_data = {}
newdx_data = {}

for file in pnr_files:
    pnr_data[file.stem] = pd.read_excel(file, header=3, dtype={"GEO ID": str})

for file in prep_files:
    prep_data[file.stem] = pd.read_excel(file, header=3, dtype={"GEO\nID": str})

for file in newdx_files:
    newdx_data[file.stem] = pd.read_excel(file, header=3, dtype={"GEO ID": str})

#print("-----------pnr-----------")
#print(next(iter(pnr_data.values())).columns)
#print("--------------------PREP---------")
#print(next(iter(prep_data.values())).iloc[2275,:])
#print("----------NEW DX--------")
#print(next(iter(newdx_data.values())).columns)

output_dataframes = {}

for key in county_IDs.keys():
    output_dataframes[key] = pd.DataFrame(columns = [
        "Year",

        "New Diagnoses Cases", 
        "New Diagnoses Rate", 
        "New Diagnoses Male Cases",	
        "New Diagnoses Male Rate", 
        "New Diagnoses Female Cases", 
        "New Diagnoses Female Rate",

        "County PrEP Users",
        "County PrEP Rate",
        "Male PrEP Users",
        "Male PrEP Rate",
        "Female PrEP Users",
        "Female PrEP Rate",

        "County PrEP-to-Need Ratio",
        "Female PrEP-to-Need Ratio",
        "Male PrEP-to-Need Ratio",
    ])
    output_dataframes[key].iloc[:,0] = years

#print(output_dataframes)

for key, output_sheet in output_dataframes.items():
    for year in years:
        for title, df in pnr_data.items():
            if str(year) in title:
                #print(title)
                #print(key)
                #print(df)
               # print("-----df AT allegheny county-----")
                #print(df.loc[df["GEO ID"]==key])

                output_sheet.loc[output_sheet.iloc[:,0] == year, "County PrEP-to-Need Ratio"] = df.loc[df['GEO ID'] == key, "County\nPrEP-to-Need Ratio"].iloc[0]
                output_sheet.loc[output_sheet.iloc[:,0] == year, "Male PrEP-to-Need Ratio"] = df.loc[df['GEO ID'] == key, "Male PrEP-to-Need\nRatio"].iloc[0]
                output_sheet.loc[output_sheet.iloc[:,0] == year, "Female PrEP-to-Need Ratio"] = df.loc[df['GEO ID'] == key, "Female\nPrEP-to-Need Ratio"].iloc[0]
                #print(df.loc[df['GEO ID'] == key, "County\nPrEP-to-Need Ratio"].iloc[0])
                
               # print(output_sheet)
            else:
                print("Missing year for pnr: "+str(year))

        for title, df in prep_data.items():
                    if str(year) in title:
                        print(title+' '+key)
                        print(df.loc[df['GEO\nID'] == key, "County\nPrEP\nUsers"])
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "County PrEP Users"] = df.loc[df['GEO\nID'] == key, "County\nPrEP\nUsers"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "Male PrEP Users"] = df.loc[df['GEO\nID'] == key, "Male\nPrEP\nUsers"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "Female PrEP Users"] = df.loc[df['GEO\nID'] == key, "Female\nPrEP\nUsers"].iloc[0]

                        output_sheet.loc[output_sheet.iloc[:,0] == year, "County PrEP Rate"] = df.loc[df['GEO\nID'] == key, "County\nPrEP\nRate"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "Male PrEP Rate"] = df.loc[df['GEO\nID'] == key, "Male\nPrEP\nRate"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "Female PrEP Rate"] = df.loc[df['GEO\nID'] == key, "Female\nPrEP\nRate"].iloc[0]
                    else:
                        print("Missing year for prep: "+str(year))

        for title, df in newdx_data.items():
                    if str(year) in title:
                        print(title)
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "New Diagnoses Cases"] = df.loc[df['GEO ID'] == key, "New Diagnoses\nCases"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "New Diagnoses Male Cases"] = df.loc[df['GEO ID'] == key, "New Diagnoses\nMale Rate"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "New Diagnoses Female Cases"] = df.loc[df['GEO ID'] == key, "New Diagnoses\nFemale Cases"].iloc[0]

                        output_sheet.loc[output_sheet.iloc[:,0] == year, "New Diagnoses Rate"] = df.loc[df['GEO ID'] == key, "New Diagnoses\nRate"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "New Diagnoses Male Rate"] = df.loc[df['GEO ID'] == key, "New Diagnoses\nMale Rate"].iloc[0]
                        output_sheet.loc[output_sheet.iloc[:,0] == year, "New Diagnoses Female Rate"] = df.loc[df['GEO ID'] == key, "New Diagnoses\nFemale Rate"].iloc[0]
                        
                        
                        #print(output_sheet)
                    else:
                        print("Missing year for newdx: "+str(year))

with pd.ExcelWriter("/workspaces/codespaces-blank/Consolidated_AIDSVu_data.xlsx", engine="openpyxl") as writer:
    for geo_id, df in output_dataframes.items():
         df.to_excel(writer, sheet_name=county_IDs[geo_id], index=False)

