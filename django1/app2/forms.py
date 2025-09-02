from django import forms
class inputform(forms.Form):
    input1=forms.CharField(max_length=10,label="Enter your College USN ")
    input2=forms.DateField(label="Enter Activation Date as yyyy-MM-dd")