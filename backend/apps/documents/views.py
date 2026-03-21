from django.shortcuts import render
from .models import Document
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import DocumentUploadForm

@login_required
def document_list_view(request):
    documents = Document.objects.filter(user=request.user)
    return render(request, "documents/document_list.html", {"documents": documents})

@login_required
def document_upload_view(request):
    if request.method == "POST":
        form = DocumentUploadForm(request.POST, request.FILES)

        if form.is_valid():
            document = form.save(commit=False)
            document.user = request.user
            document.file_size = request.FILES['file'].size
            document.save()

            return redirect("documents:list")
    else:
        form = DocumentUploadForm()

    return render(request, "documents/document_upload.html", {"form": form})


@login_required
def document_delete_view(request, pk):
    document = Document.objects.get(pk=pk, user=request.user)

    if request.method == "POST":
        document.delete()
        return redirect("documents:list")

    return render(request, "documents/document_confirm_delete.html", {"document": document})

