# Nạp file SIM-PCB40-den-23-11.csv vào mã SIM-PCB40 và tính lại dự báo (không sửa code dự án)
from apps.masterdata.models import Product
from apps.inventory.simulation import load_simulated, parse_csv
from apps.inventory.services import calc_param

p = Product.objects.get(code="SIM-PCB40")
with open("SIM-PCB40-den-23-11.csv", "rb") as f:
    load_simulated(p, parse_csv(f.read()))
rp, _ = calc_param(p)
print(f"SIM-PCB40: WAPE {float(rp.wape) * 100:.2f}% (cach cu {float(rp.wape_baseline) * 100:.2f}%)")
