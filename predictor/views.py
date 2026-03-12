
import pickle, os
from django.shortcuts import render

model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'mlr_model.pkl')

with open(model_path,'rb') as f:
    model = pickle.load(f)

def home(request):
    prediction=None

    if request.method=='POST':
        apps=float(request.POST.get("apps"))
        notifications=float(request.POST.get("notifications"))
        pickups=float(request.POST.get("pickups"))

        prediction = round(model.predict([[apps,notifications,pickups]])[0],2)

    return render(request,'index.html',{'prediction':prediction})
