from django.contrib import admin
from ad_min.models import seagrass, hydra

# Register your models here.

@admin.register(seagrass)
class SeagrassAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'emp_id', 'department', 'approve', 'reject']
    list_filter = ['approve', 'reject', 'login', 'logout']
    search_fields = ['name', 'email', 'emp_id']
    readonly_fields = ['password']

@admin.register(hydra)
class HydraAdmin(admin.ModelAdmin):
    list_display = ['project_id', 'status', 'aqua_scanned', 'stress_scanned', 'bio_scanned', 'eco_scanned']
    list_filter = ['status', 'aqua_scanned', 'stress_scanned', 'bio_scanned', 'eco_scanned']
    search_fields = ['project_id']
    fieldsets = (
        ('Project Information', {
            'fields': ('project_id', 'status')
        }),
        ('Module 1 - AquaForge', {
            'fields': ('material_type', 'box_size', 'ocean_depth_range', 'seagrass_type',
                      'encrypted_material_type', 'encrypted_box_size', 'encrypted_ocean_depth_range',
                      'encrypted_seagrass_type', 'aqua_decryption_key', 'aqua_get_key', 'aqua_decrypt',
                      'decrypted_material_type', 'decrypted_box_size', 'decrypted_ocean_depth_range',
                      'decrypted_seagrass_type', 'surface_area_of_box', 'volume_of_material',
                      'weight_of_material', 'weight_in_kilograms'),
            'classes': ('collapse',)
        }),
        ('Module 2 - StressEval', {
            'fields': ('encrypted_surface_area_of_box', 'encrypted_volume_of_material',
                      'encrypted_weight_of_material', 'encrypted_weight_in_kilograms',
                      'stress_decryption_key', 'stress_get_key', 'stress_decrypt',
                      'decrypted_surface_area_of_box', 'decrypted_volume_of_material',
                      'decrypted_weight_of_material', 'decrypted_weight_in_kilograms',
                      'pressure_bar', 'pressure_pass', 'leakage_pass', 'leakage_detected', 'durability_score'),
            'classes': ('collapse',)
        }),
        ('Module 3 - BioMonitor', {
            'fields': ('encrypted_pressure_bar', 'encrypted_pressure_pass', 'encrypted_leakage_pass',
                      'encrypted_durability_score', 'bio_decryption_key', 'bio_get_key', 'bio_decrypt',
                      'decrypted_pressure_bar', 'decrypted_pressure_pass', 'decrypted_leakage_pass',
                      'decrypted_durability_score', 'available_seed_space', 'seed_growth_time'),
            'classes': ('collapse',)
        }),
        ('Module 4 - EcoReport', {
            'fields': ('encrypted_available_seed_space', 'encrypted_seed_growth_time',
                      'eco_decryption_key', 'eco_get_key', 'eco_decrypt',
                      'decrypted_available_seed_space', 'decrypted_seed_growth_time',
                      'area_used', 'co2_absorbed', 'animals_supported', 'protection_score'),
            'classes': ('collapse',)
        }),
        ('Module Status', {
            'fields': ('aqua_scanned', 'stress_scanned', 'bio_scanned', 'eco_scanned', 'report', 'rep', 'f_report')
        }),
    )
