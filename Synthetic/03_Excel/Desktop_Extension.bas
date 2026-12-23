Attribute VB_Name = "DesktopExtension"
Option Explicit
' Run once from an imported module in a separate .xlsm copy in Excel 365 for Windows.
Public Sub AddReviewTools()
    Dim wb As Workbook, ws As Worksheet, pc As PivotCache, pt As PivotTable
    Dim sc As SlicerCache, shp As Shape, t As ListObject, j As Long
    Set wb = ThisWorkbook
    Set t = wb.Worksheets("Cleaned").ListObjects("CleanedTable")
    If t.ListColumns.Count <> 15 Then Err.Raise 5, , "Start with a fresh copy."
    With t.ListColumns.Add
        .Name = "Period"
        .DataBodyRange.Formula = "=DATE([@Year],[@Month],1)"
        .DataBodyRange.NumberFormat = "mmm yyyy"
    End With
    Application.Calculate
    Set ws = wb.Worksheets.Add(After:=wb.Sheets(wb.Sheets.Count))
    ws.Name = "Territory review"
    Set pc = wb.PivotCaches.Create(xlDatabase, t.Name, xlPivotTableVersion15)
    Set pt = pc.CreatePivotTable(ws.Range("B6"), "TerritorySales")
    pt.PivotFields("State").Orientation = xlRowField
    pt.AddDataField pt.PivotFields("Net"), "Billed sales", xlSum
    pt.DataFields(1).NumberFormat = "#,##0.00"
    ws.Columns("B:C").ColumnWidth = 23
    ws.Activate
    pt.TableRange1.Select
    Set shp = ws.Shapes.AddChart2(201, xlBarClustered, 340, 115, 510, 325)
    shp.Chart.SetSourceData pt.TableRange1
    shp.Chart.HasTitle = True
    shp.Chart.ChartTitle.Text = "Territory sales (INR)"
    Set sc = wb.SlicerCaches.Add2(pt, "State")
    sc.Slicers.Add ws, , "StateSelection", "State", 110, 870, 180, 330
    Set sc = wb.SlicerCaches.Add2(pt, "Period", , xlTimeline)
    sc.Slicers.Add ws, , "PeriodSelection", "Period", 5, 340, 510, 95
    ws.Range("B26").Value = "State"
    ws.Range("C26").Value = "Distributor"
    ws.Range("G28").Formula2 = "=SORT(UNIQUE(CleanedTable[State]))"
    ws.Range("I28").Formula2 = "=LET(ids,CleanedTable[Distributor],SORT(UNIQUE(FILTER(ids,CleanedTable[State]=B27,""""))))"
    ws.Range("B27").Validation.Add Type:=xlValidateList, Formula1:="=$G$28#"
    ws.Range("B27").Value = ws.Range("G28").Value
    ws.Range("C27").Validation.Add Type:=xlValidateList, Formula1:="=$I$28#"
    ws.Range("B29").Value = "Distributor sales (INR)"
    ws.Range("C29").Formula = "=SUMIFS(CleanedTable[Net],CleanedTable[Distributor],C27,CleanedTable[State],B27)"
End Sub
