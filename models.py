from django.db import models

class NozzleRejection(models.Model):
    date_time = models.DateTimeField(auto_now_add=True)
    inspection_no = models.CharField(max_length=100)
    shift_choices = [
        ('I', 'I'),
        ('II', 'II'),
        ('G', 'G'),
    ]
    shift = models.CharField(max_length=2, choices=shift_choices)
    qty_check = models.IntegerField()

    # Rejection details
    laser_cut = models.IntegerField(default=0)
    laser_overlap = models.IntegerField(default=0)
    laser_missing = models.IntegerField(default=0)
    rust = models.IntegerField(default=0)
    damage = models.IntegerField(default=0)

    def __str__(self):
        return f"Inspection {self.inspection_no} - Shift {self.shift}"
