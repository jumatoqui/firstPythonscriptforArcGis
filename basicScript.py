import arcpy

arcpy.env.workspace = r"C:\Users\JUANTORRES\Desktop\FLINDERS gis\esricertificate\esricertificate.gdb"
print(arcpy.env.workspace)


arcpy.PairwiseBuffer_analysis(
    in_features="BuildingFootprints_Nort_Clip",
    out_feature_class="CircusInCampus50",
    buffer_distance_or_field="80 Meters",
    dissolve_option="NONE",
    dissolve_field="ALL",
    method="PLANAR")


