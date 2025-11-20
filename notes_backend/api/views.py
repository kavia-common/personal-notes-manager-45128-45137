from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.request import Request
from rest_framework.permissions import AllowAny
from .models import Note
from .serializers import NoteSerializer


@api_view(['GET'])
def health(request: Request):
    """
    Health check endpoint.

    Returns 200 OK with a simple JSON body to indicate the server is up.
    """
    return Response({"message": "Server is up!"})


# PUBLIC_INTERFACE
class NoteViewSet(viewsets.ModelViewSet):
    """
    ViewSet providing CRUD operations for Notes.

    Endpoints (router-based under /api/notes/):
    - POST /api/notes/           -> create a note
    - GET /api/notes/            -> list notes
    - GET /api/notes/{id}/       -> retrieve a note
    - PUT /api/notes/{id}/       -> update a note (full)
    - PATCH /api/notes/{id}/     -> partial update
    - DELETE /api/notes/{id}/    -> delete a note
    """
    queryset = Note.objects.all().order_by('-created_at')
    serializer_class = NoteSerializer
    permission_classes = [AllowAny]

    def create(self, request: Request, *args, **kwargs):
        """
        Create a new note.
        Request body: { "title": "...", "content": "..." }
        Returns: 201 Created with the created note JSON.
        """
        return super().create(request, *args, **kwargs)

    def list(self, request: Request, *args, **kwargs):
        """
        List notes ordered by newest first.
        Returns: 200 OK with an array of notes.
        """
        return super().list(request, *args, **kwargs)

    def retrieve(self, request: Request, *args, **kwargs):
        """
        Retrieve a note by ID.
        """
        return super().retrieve(request, *args, **kwargs)

    def update(self, request: Request, *args, **kwargs):
        """
        Update a note by ID (full update).
        """
        return super().update(request, *args, **kwargs)

    def partial_update(self, request: Request, *args, **kwargs):
        """
        Partially update a note by ID.
        """
        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request: Request, *args, **kwargs):
        """
        Delete a note by ID.
        """
        return super().destroy(request, *args, **kwargs)
