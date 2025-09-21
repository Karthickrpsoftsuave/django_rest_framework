from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student


class StudentAPI(APIView):

    def get(self, request):
        all_students = Student.objects.all().values()
        return Response(all_students)
    def post(self, request):
        
        print(request.data)

        new_student = Student(
            name=request.data['name'],
            age=request.data.get('age')
        )
        new_student.save()
        return Response("Student created successfully")
    

    def put(self, request,id):
        student = Student.objects.filter(id=id)
        student.update(
            name=request.data['name'],
            age=request.data['age']
        )
        return Response("Student updated successfully")
    
    def delete(self, request,id):
        student = Student.objects.get(id=id)
        student.delete()
        return Response("Student deleted successfully")

class Studentcheck(APIView):
    def post(self,request):
        print(request.data)

        return Response("success")