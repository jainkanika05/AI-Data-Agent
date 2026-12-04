from agents.data_agent import data_agent
from langchain_core.messages import HumanMessage
from Models.schema import DataAgentSchema

if __name__ == "__main__":
    request = DataAgentSchema(
        messages=[
            HumanMessage(
                content="""
I want to transform the data stored in
'C:\\Kanika\\AI_Data_Agent\\data\\extract\\extracted_data.csv'
and save the transformed data in
'C:\\Kanika\\AI_Data_Agent\\data\\transform' in CSV format.
The transformation should filter the data to show bulbasaur Pokemon only.
"""
            )
        ],
        route_response="",
    )

    response = data_agent.invoke(request)

    print(response)