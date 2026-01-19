#!/usr/bin/env python3
"""
Parse CDD diff file and export to Excel
"""
import re
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

def parse_diff(diff_file):
    """Parse unified diff file and extract changes"""
    changes = []
    
    with open(diff_file, 'r') as f:
        lines = f.readlines()
    
    current_section = ""
    current_hunk = []
    line_num_old = 0
    line_num_new = 0
    
    i = 0
    while i < len(lines):
        line = lines[i].rstrip('\n')
        
        # Skip header lines
        if line.startswith('---') or line.startswith('+++'):
            i += 1
            continue
        
        # Hunk header: @@ -old_start,old_count +new_start,new_count @@
        if line.startswith('@@'):
            match = re.match(r'@@ -(\d+),?\d* \+(\d+),?\d* @@', line)
            if match:
                line_num_old = int(match.group(1))
                line_num_new = int(match.group(2))
            i += 1
            continue
        
        # Track section headers
        if line.startswith(' ') and ('##' in line or '###' in line or '####' in line):
            current_section = line.strip().lstrip('#').strip()
        
        # Process changes
        if line.startswith('-') and not line.startswith('---'):
            # Removed line
            content = line[1:]
            # Check if next line is an addition (modification)
            if i + 1 < len(lines) and lines[i + 1].startswith('+'):
                next_content = lines[i + 1].rstrip('\n')[1:]
                changes.append({
                    'type': 'Modified',
                    'section': current_section,
                    'line_old': line_num_old,
                    'line_new': line_num_new,
                    'old_content': content[:500],  # Truncate long content
                    'new_content': next_content[:500],
                })
                i += 2
                line_num_old += 1
                line_num_new += 1
                continue
            else:
                changes.append({
                    'type': 'Removed',
                    'section': current_section,
                    'line_old': line_num_old,
                    'line_new': '-',
                    'old_content': content[:500],
                    'new_content': '',
                })
                line_num_old += 1
        elif line.startswith('+') and not line.startswith('+++'):
            # Added line
            content = line[1:]
            changes.append({
                'type': 'Added',
                'section': current_section,
                'line_old': '-',
                'line_new': line_num_new,
                'old_content': '',
                'new_content': content[:500],
            })
            line_num_new += 1
        else:
            # Context line
            if line.startswith(' '):
                line_num_old += 1
                line_num_new += 1
        
        i += 1
    
    return changes

def create_excel(changes, output_file):
    """Create Excel file from changes"""
    wb = Workbook()
    ws = wb.active
    ws.title = "CDD Diff A15 vs A16"
    
    # Define styles
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="2E7D32", end_color="2E7D32", fill_type="solid")
    added_fill = PatternFill(start_color="C8E6C9", end_color="C8E6C9", fill_type="solid")
    removed_fill = PatternFill(start_color="FFCDD2", end_color="FFCDD2", fill_type="solid")
    modified_fill = PatternFill(start_color="FFF9C4", end_color="FFF9C4", fill_type="solid")
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # Headers
    headers = ['#', 'Type', 'Section', 'Line (A15)', 'Line (A16)', 'Old Content (A15)', 'New Content (A16)']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = thin_border
    
    # Data rows
    for idx, change in enumerate(changes, 1):
        row = idx + 1
        
        ws.cell(row=row, column=1, value=idx)
        ws.cell(row=row, column=2, value=change['type'])
        ws.cell(row=row, column=3, value=change['section'][:100])
        ws.cell(row=row, column=4, value=str(change['line_old']))
        ws.cell(row=row, column=5, value=str(change['line_new']))
        ws.cell(row=row, column=6, value=change['old_content'])
        ws.cell(row=row, column=7, value=change['new_content'])
        
        # Apply color based on type
        if change['type'] == 'Added':
            fill = added_fill
        elif change['type'] == 'Removed':
            fill = removed_fill
        else:
            fill = modified_fill
        
        for col in range(1, 8):
            cell = ws.cell(row=row, column=col)
            cell.fill = fill
            cell.border = thin_border
            cell.alignment = Alignment(vertical='top', wrap_text=True)
    
    # Column widths
    ws.column_dimensions['A'].width = 6
    ws.column_dimensions['B'].width = 12
    ws.column_dimensions['C'].width = 40
    ws.column_dimensions['D'].width = 10
    ws.column_dimensions['E'].width = 10
    ws.column_dimensions['F'].width = 60
    ws.column_dimensions['G'].width = 60
    
    # Freeze header row
    ws.freeze_panes = 'A2'
    
    # Add summary sheet
    ws2 = wb.create_sheet("Summary")
    ws2['A1'] = "Android 15 vs 16 CDD Diff Summary"
    ws2['A1'].font = Font(bold=True, size=14)
    
    # Count by type
    added_count = sum(1 for c in changes if c['type'] == 'Added')
    removed_count = sum(1 for c in changes if c['type'] == 'Removed')
    modified_count = sum(1 for c in changes if c['type'] == 'Modified')
    
    ws2['A3'] = "Type"
    ws2['B3'] = "Count"
    ws2['A3'].font = Font(bold=True)
    ws2['B3'].font = Font(bold=True)
    
    ws2['A4'] = "Added"
    ws2['B4'] = added_count
    ws2['A4'].fill = added_fill
    
    ws2['A5'] = "Removed"
    ws2['B5'] = removed_count
    ws2['A5'].fill = removed_fill
    
    ws2['A6'] = "Modified"
    ws2['B6'] = modified_count
    ws2['A6'].fill = modified_fill
    
    ws2['A7'] = "Total"
    ws2['B7'] = len(changes)
    ws2['A7'].font = Font(bold=True)
    ws2['B7'].font = Font(bold=True)
    
    wb.save(output_file)
    print(f"Saved to {output_file}")
    print(f"Total changes: {len(changes)} (Added: {added_count}, Removed: {removed_count}, Modified: {modified_count})")

def main():
    diff_file = "cdd_diff_15_vs_16.txt"
    output_file = "android_15_vs_16_cdd_diff.xlsx"
    
    print("Parsing diff file...")
    changes = parse_diff(diff_file)
    
    print(f"Found {len(changes)} changes")
    
    print("Creating Excel file...")
    create_excel(changes, output_file)

if __name__ == "__main__":
    main()
