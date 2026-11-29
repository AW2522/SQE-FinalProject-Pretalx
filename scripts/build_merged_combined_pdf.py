import os
import pypdf

downloads_dir = r"C:\Users\jehan\Downloads"
m1_pdf = os.path.join(downloads_dir, "jehangir_member1_report.pdf")
m2_pdf = os.path.join(downloads_dir, "wadood_member2_report.pdf")
m3_pdf = os.path.join(downloads_dir, "khurram_member3_report.pdf")

final_combined_pdf1 = os.path.join(downloads_dir, "Project_24I-3143_24I-3055_24I-3186_C.pdf")
final_combined_pdf2 = os.path.join(downloads_dir, "Project_24i-3143_24i-3055_24i-3186_C.pdf")
final_combined_pdf3 = os.path.join(downloads_dir, "Project_24I-3143_24I-3055_24I-3186_SectionC.pdf")

merger = pypdf.PdfWriter()

print("Merging Member 1, Member 2, and Member 3 reports into Combined Final Package...")

# Append Member 1 Report
print(f"Adding Member 1 Report: {m1_pdf}")
merger.append(m1_pdf)

# Append Member 2 Report (wadood_member2_report.pdf)
print(f"Adding Member 2 Report: {m2_pdf}")
merger.append(m2_pdf)

# Append Member 3 Report
print(f"Adding Member 3 Report: {m3_pdf}")
merger.append(m3_pdf)

with open(final_combined_pdf1, "wb") as f_out:
    merger.write(f_out)
merger.close()

# Copy to aliases
import shutil
shutil.copyfile(final_combined_pdf1, final_combined_pdf3)

size_mb = os.path.getsize(final_combined_pdf1) / (1024 * 1024)
print(f"SUCCESS! Combined Final Report generated at:")
print(f"  {final_combined_pdf1} ({size_mb:.2f} MB)")
print(f"  {final_combined_pdf3} ({size_mb:.2f} MB)")
