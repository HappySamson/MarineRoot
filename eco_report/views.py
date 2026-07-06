from django.shortcuts import render,redirect
from django.contrib import messages
from ad_min.models import seagrass,hydra
# from django.core.mail import send_mail

# # Create your views here.

# HOME

def eco_home(request):
    return render(request,"eco_report/eco_home.html")

# eco_report register and login:


def eco_welcome(request):
    return render(request, 'eco_report/welcome.html')





import json
import datetime
import hashlib
import base64
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib import messages
from Crypto.Random import get_random_bytes
from ad_min.utils import Cybernetics, encrypt_data, decrypt_data, get_or_create_key, encode_key, decode_key


# Admin protocols using Cybernetics
def bio_final_report(request):
    data = hydra.objects.all()
    cyber = Cybernetics()

    if data.exists():
        if data[0].eco_decryption_key:
            key = base64.b64decode(data[0].eco_decryption_key)
        else:
            key = get_random_bytes(16)
    else:
        key = get_random_bytes(16)

    for item in data:
        e_seed_space = encrypt_data(str(item.available_seed_space) if item.available_seed_space else '0', key)
        e_growth_time = encrypt_data(str(item.seed_growth_time) if item.seed_growth_time else '0', key)

        cyber.log_operation('available_seed_space', e_seed_space)
        cyber.log_operation('seed_growth_time', e_growth_time)

        item.encrypted_available_seed_space = e_seed_space
        item.encrypted_seed_growth_time = e_growth_time
        item.eco_decryption_key = base64.b64encode(key).decode('utf-8')
        item.save()

    return render(request, 'eco_report/bio_final_report.html', {'data': data})


# Generate and send decryption key
def getkey_eco(request, project_id):
    data = hydra.objects.get(project_id=project_id)

    # Get or create the key (don't generate a new one if it exists)
    encoded_key, key_bytes = get_or_create_key(data, 'eco_decryption_key')
    
    data.eco_get_key = True
    data.save()

    print(f"Key for {project_id}: {encoded_key}")

    send_mail(
        'eco-report: Decryption key',
        f'Hi eco-report,\nYour Decryption key for Decrypting "{data.project_id}" Record is "{encoded_key}".\n'
        'Please use the provided key to decrypt the records.\n\nThank You',
        'anvi.aadiv@gmail.com',
        ['sson76628@gmail.com'],
        fail_silently=False,
    )

    messages.info(request, f"Decryption Key sent to {data.project_id} Successfully.")
    return redirect('/bio_final_report/')


# View for decryption form
def decrypt_data_eco(request, project_id):
    d = hydra.objects.get(project_id=project_id)
    if request.method == "POST":
        decryption_key = request.POST['decryption_key']
        key = base64.b64decode(decryption_key)

        print(f"Decryption key entered: {decryption_key}")
        print(f"Stored decryption key: {d.eco_decryption_key}")

        stored_key = base64.b64decode(d.eco_decryption_key)

        if stored_key == key:
            try:
                decrypted_seed_space = decrypt_data(d.encrypted_available_seed_space, stored_key)
                decrypted_growth_time = decrypt_data(d.encrypted_seed_growth_time, stored_key)

                d.decrypted_available_seed_space = decrypted_seed_space
                d.decrypted_seed_growth_time = decrypted_growth_time

                d.eco_decrypt = True
                d.save()

                messages.info(request, f'{d.project_id}: Decryption Successful ')
                return redirect('/bio_final_report/')
            except ValueError as e:
                messages.error(request, f'Decryption error: {str(e)}')
                print(f"Decryption error: {str(e)}")
        else:
            messages.error(request, f'{d.project_id}: Wrong Key, Kindly enter the correct key to continue.')

    return redirect('/bio_final_report/')





# eco_scanning

def eco_scan(request):
    data = hydra.objects.all()
    return render(request,"eco_report/eco_scan.html",{'data': data})


def eco_calculation(request, project_id):
    hydra_object = hydra.objects.get(project_id=project_id)

    # Use the project-specific bio-monitor values for eco calculations.
    try:
        seed_space = int(hydra_object.available_seed_space or 0)
    except (ValueError, TypeError):
        seed_space = 0

    try:
        growth_time = float(hydra_object.seed_growth_time or 0)
    except (ValueError, TypeError):
        growth_time = 0.0

    # Convert seed space to usable area in square meters.
    # The bio_monitor step stores the number of seeds for the usable area, with one seed per 100 cm².
    usable_area_m2 = round((seed_space * 100) / 10000, 2)

    # CO2 absorption is proportional to the usable area.
    co2_per_m2 = 83.6
    co2_absorbed = round(usable_area_m2 * co2_per_m2, 2)

    # Marine animals supported scale with usable area.
    animals_per_m2 = 30
    animals_supported = int(round(usable_area_m2 * animals_per_m2))

    # Protection score depends on seed growth time, making the score vary by project.
    if growth_time > 0:
        protection_score = round(max(6.0, min(10.0, 10.0 - ((growth_time - 20) * 0.1))), 1)
    else:
        protection_score = 9.5

    hydra_object.area_used = usable_area_m2
    hydra_object.co2_absorbed = co2_absorbed
    hydra_object.animals_supported = animals_supported
    hydra_object.protection_score = protection_score

    hydra_object.eco_scanned = True
    hydra_object.status = "Completed"
    hydra_object.rep = True
    hydra_object.save()

    messages.info(request, f"{project_id} :: eco_report Processed Successfully")
    return redirect("/eco_scan/")



# eco file

def eco_file(request):
    data=hydra.objects.filter(eco_scanned=True)
    return render(request,"eco_report/eco_file.html",{'data':data})

# Logout

def eco_logout(request):
    messages.info(request, 'eco_report Logout successful')
    return redirect('/')