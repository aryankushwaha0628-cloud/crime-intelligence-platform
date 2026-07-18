from graph.crime_graph import crime_graph

result = crime_graph.invoke({
    "query": "Generate crime report"
})

print(result["response"])