
import pandas as pd
import matplotlib.pyplot as plt
import os
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage

def upload_csv(request):
    chart = None

    if request.method == "POST":
        csv_file = request.FILES.get("csv_file")
        chart_type = request.POST.get("chart")

        fs = FileSystemStorage()
        filename = fs.save(csv_file.name, csv_file)
        file_path = fs.path(filename)

        df = pd.read_csv(file_path)

        plt.figure(figsize=(6,4))

        if chart_type == "bar":
            df.iloc[:,0].value_counts().plot(kind='bar')#Bar chart create
        elif chart_type == "line":
            df.iloc[:,0].value_counts().plot(kind='line')#Line chart create
        elif chart_type == "pie":
            df.iloc[:,0].value_counts().plot(kind='pie')#Pie chart create
        elif chart_type == "hist": #create Histogram
            df.select_dtypes(include='number').hist()

        chart_path = "static/chart.png"#Image create
        plt.savefig(chart_path)
        plt.close()

        chart = chart_path

    return render(request, "index.html", {"chart": chart})
