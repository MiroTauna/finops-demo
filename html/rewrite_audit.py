# -*- coding: utf-8 -*-
import os

out_path = r'd:\claudeprojects\finops-demo\html\审核规则.html'

# Build the new file content
content = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>审核规则配置</title>
<style>
  :root {
    --primary-50: #eff6ff; --primary-100: #dbeafe; --primary-200: #bfdbfe;
    --primary-500: #3b82f6; --primary-600: #2563eb; --primary-700: #1d4ed8;
    --success-50: #f0fdf4; --success-100: #dcfce7; --success-500: #22c55e; --success-600: #16a34a;
    --danger-50: #fef2f2; --danger-100: #fee2e2; --danger-500: #ef4444; --danger-600: #dc2626;
    --warning-50: #fffbeb; --warning-500: #f59e0b; --warning-600: #d97706;
    --neutral-50: #f8fafc; --neutral-100: #f1f5f9; --neutral-200: #e2e8f0;
    --neutral-300: #cbd5e1; --neutral-400: #94a3b8; --neutral-500: #64748b;
    --neutral-600: #475569; --neutral-700: #334155; --neutral-800: #1e293b; --neutral-900: #0f172a;
    --text-primary: #1e293b; --text-secondary: #475569; --text-tertiary: #94a3b8;
    --border-default: #e2e8f0; --border-light: #f1f5f9;
    --bg-white: #ffffff; --bg-page: #f8fafc;
    --radius-sm: 6px; --radius-md: 8px; --radius-lg: 12px;
    --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px;
    --space-5: 20px; --space-6: 24px; --space-8: 32px; --space-10: 40px;
    --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
    --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1);
    --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    background: var(--bg-page); color: var(--text-primary); font-size: 14px;
    line-height: 1.5; padding: var(--space-8); min-height: 100vh;
  }

  .page-header { margin-bottom: var(--space-8); }
  .page-title { font-size: 20px; font-weight: 700; margin-bottom: var(--space-2); }
  .page-desc { font-size: 13px; color: var(--text-secondary); }

  .btn {
    display: inline-flex; align-items: center; justify-content: center; gap: var(--space-2);
    padding: var(--space-2) var(--space-4); border-radius: var(--radius-md); font-size: 13px;
    font-weight: 500; font-family: inherit; cursor: pointer; transition: all 0.2s;
    border: 1px solid transparent; outline: none; white-space: nowrap;
  }
  .btn-primary { background: var(--primary-600); color: white; border-color: var(--primary-600); }
  .btn-primary:hover { background: var(--primary-700); }
  .btn-ghost { background: transparent; color: var(--text-secondary); border-color: var(--border-default); }
  .btn-ghost:hover { background: var(--neutral-50); color: var(--text-primary); }
  .btn-danger { background: transparent; color: var(--danger-500); border-color: transparent; }
  .btn-danger:hover { background: var(--danger-50); }
  .btn-sm { padding: var(--space-1) var(--space-3); font-size: 12px; }
  .btn-icon { padding: var(--space-2); width: 32px; height: 32px; }

  /* ===== 切换Tab ===== */
  .tab-container { margin-bottom: var(--space-6); }
  .tab-list {
    display: flex; background: var(--bg-white); border: 1px solid var(--border-default);
    border-radius: var(--radius-lg); overflow: hidden;
  }
  .tab-button {
    flex: 1; padding: var(--space-4) var(--space-5); border: none; background: var(--bg-white);
    color: var(--text-secondary); font-size: 14px; font-weight: 600; cursor: pointer;
    transition: all 0.2s; border-right: 1px solid var(--border-default);
    display: flex; align-items: center; justify-content: center; gap: var(--space-2);
  }
  .tab-button:last-child { border-right: none; }
  .tab-button:hover { background: var(--neutral-50); color: var(--text-primary); }
  .tab-button.is-active { background: var(--primary-50); color: var(--primary-600); }
  .tab-button svg { width: 18px; height: 18px; }
  .tab-content { display: none; }
  .tab-content.is-active { display: block; }

  /* ===== 人工审核规则（保留原有样式） ===== */
  .toolbar {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: var(--space-5); padding: var(--space-4) var(--space-5);
    background: var(--bg-white); border: 1px solid var(--border-default); border-radius: var(--radius-lg);
  }
  .toolbar-left { display: flex; align-items: center; gap: var(--space-2); font-size: 13px; color: var(--text-secondary); }
  .toolbar-left .count { font-weight: 600; color: var(--primary-600); }

  .rule-list { display: flex; flex-direction: column; gap: var(--space-4); }

  .rule-card {
    background: var(--bg-white); border: 1px solid var(--border-default);
    border-radius: var(--radius-lg); transition: all 0.2s; position: relative;
  }
  .rule-card:hover { border-color: var(--primary-300); box-shadow: var(--shadow-md); }
  .rule-card.is-editing { border-color: var(--primary-500); box-shadow: var(--shadow-lg); }
  .rule-card.is-child { margin-left: 48px; position: relative; }
  .rule-card.is-child::before {
    content: ''; position: absolute; left: -32px; top: -16px;
    width: 2px; height: calc(50% + 16px); background: var(--primary-200);
  }
  .rule-card.is-child::after {
    content: ''; position: absolute; left: -32px; top: 50%;
    width: 24px; height: 2px; background: var(--primary-200); border-radius: 0 2px 2px 0;
  }
  .cascade-badge {
    position: absolute; left: -28px; top: 50%; transform: translateY(-50%);
    width: 20px; height: 20px; background: var(--primary-500); color: white;
    border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-size: 10px; font-weight: 700; z-index: 2;
  }
  .rule-card-header {
    display: flex; align-items: flex-start; gap: var(--space-4);
    padding: var(--space-5) var(--space-6);
  }
  .rule-number {
    flex-shrink: 0; width: 28px; height: 28px; display: flex;
    align-items: center; justify-content: center; background: var(--primary-50);
    color: var(--primary-600); font-weight: 700; font-size: 13px;
    border-radius: var(--radius-md); margin-top: 2px;
  }
  .rule-body { flex: 1; min-width: 0; }
  .rule-title-row {
    display: flex; align-items: center; gap: var(--space-3); margin-bottom: var(--space-3); flex-wrap: wrap;
  }
  .rule-title { font-size: 16px; font-weight: 700; color: var(--text-primary); line-height: 1.4; }
  .rule-type-tag {
    flex-shrink: 0; display: inline-flex; align-items: center; gap: var(--space-1);
    padding: 2px var(--space-3); border-radius: var(--radius-sm); font-size: 12px;
    font-weight: 500; border: 1px solid transparent;
  }
  .tag-radio { background: var(--primary-50); color: var(--primary-600); border-color: var(--primary-100); }
  .tag-checkbox { background: var(--success-50); color: var(--success-600); border-color: #bbf7d0; }
  .options-list { display: flex; flex-direction: column; gap: var(--space-2); }
  .option-item {
    display: flex; align-items: flex-start; gap: var(--space-3);
    padding: var(--space-3) var(--space-4); background: var(--neutral-50);
    border: 1px solid var(--border-default); border-radius: var(--radius-md); transition: all 0.2s;
  }
  .option-item:hover { border-color: var(--primary-300); background: var(--primary-50); }
  .option-item.is-trigger { border-color: var(--danger-200); background: var(--danger-50); }
  .option-icon { flex-shrink: 0; width: 18px; height: 18px; margin-top: 1px; color: var(--text-tertiary); }
  .option-item.is-trigger .option-icon { color: var(--danger-500); }
  .option-content { flex: 1; min-width: 0; }
  .option-label { font-size: 14px; font-weight: 500; color: var(--text-primary); }
  .option-remark { font-size: 12px; color: var(--text-tertiary); margin-top: 2px; }
  .option-cascade-tag {
    flex-shrink: 0; display: inline-flex; align-items: center; gap: var(--space-1);
    padding: 2px var(--space-2); background: var(--danger-500); color: white;
    border-radius: var(--radius-sm); font-size: 11px; font-weight: 600;
    margin-left: auto; align-self: center;
  }
  .cascade-info {
    display: flex; align-items: center; gap: var(--space-2);
    margin-top: var(--space-3); padding: var(--space-2) var(--space-3);
    background: var(--primary-50); border: 1px dashed var(--primary-200);
    border-radius: var(--radius-md); font-size: 12px; color: var(--primary-600);
  }
  .rule-actions {
    flex-shrink: 0; display: flex; gap: var(--space-1);
    opacity: 0; transition: opacity 0.2s;
  }
  .rule-card:hover .rule-actions { opacity: 1; }
  .rule-edit-form {
    padding: 0 var(--space-6) var(--space-6);
    border-top: 1px solid var(--border-light); margin-top: var(--space-2); padding-top: var(--space-5);
  }
  .form-section { margin-bottom: var(--space-5); }
  .form-label {
    display: block; font-size: 13px; font-weight: 600; color: var(--text-primary);
    margin-bottom: var(--space-2);
  }
  .form-label .required { color: var(--danger-500); margin-left: 2px; }
  .form-hint { font-size: 12px; color: var(--text-tertiary); margin-bottom: var(--space-3); }
  .input, .textarea, .select {
    width: 100%; padding: var(--space-2) var(--space-3); border: 1px solid var(--border-default);
    border-radius: var(--radius-md); font-size: 14px; font-family: inherit;
    color: var(--text-primary); background: var(--bg-white); transition: all 0.2s; outline: none;
  }
  .input:focus, .textarea:focus, .select:focus {
    border-color: var(--primary-500); box-shadow: 0 0 0 3px var(--primary-50);
  }
  .textarea { resize: vertical; min-height: 60px; line-height: 1.5; }
  .options-editor { display: flex; flex-direction: column; gap: var(--space-2); }
  .option-edit-row {
    display: flex; flex-direction: column; gap: var(--space-2);
    padding: var(--space-3); border: 1px solid var(--border-default);
    border-radius: var(--radius-md); background: var(--bg-white); transition: all 0.2s;
  }
  .option-edit-main { display: flex; align-items: center; gap: var(--space-2); }
  .option-edit-main .input { flex: 1; }
  .form-actions { display: flex; justify-content: flex-end; gap: var(--space-3); padding-top: var(--space-4); border-top: 1px solid var(--border-light); }
  .empty-state { text-align: center; padding: var(--space-10); color: var(--text-tertiary); }
  .category-selector { display: flex; gap: var(--space-3); margin-bottom: var(--space-4); }
  .category-option {
    flex: 1; padding: var(--space-4); border: 2px solid var(--border-default);
    border-radius: var(--radius-md); cursor: pointer; transition: all 0.2s;
  }
  .type-selector { display: flex; gap: var(--space-3); margin-bottom: var(--space-4); }
  .type-option {
    flex: 1; padding: var(--space-4); border: 2px solid var(--border-default);
    border-radius: var(--radius-md); cursor: pointer; text-align: center; transition: all 0.2s;
  }
  .divider { height: 1px; background: var(--border-default); margin: var(--space-6) 0; }
  .history-section { margin-top: var(--space-10); }
  .section-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: var(--space-5); }
  .section-title { font-size: 16px; font-weight: 700; }
  .history-list { display: flex; flex-direction: column; gap: var(--space-3); }
  .history-item {
    display: flex; align-items: center; gap: var(--space-4);
    padding: var(--space-4) var(--space-5); background: var(--bg-white);
    border: 1px solid var(--border-default); border-radius: var(--radius-md);
  }
  .history-avatar {
    width: 36px; height: 36px; border-radius: 50%; background: var(--primary-50);
    color: var(--primary-600); display: flex; align-items: center; justify-content: center;
    font-weight: 600; font-size: 14px; flex-shrink: 0;
  }
  .history-content { flex: 1; min-width: 0; }
  .history-action { font-size: 14px; margin-bottom: 2px; }
  .history-action strong { color: var(--primary-600); }
  .history-meta { font-size: 12px; color: var(--text-tertiary); }
  .history-time { font-size: 12px; color: var(--text-tertiary); flex-shrink: 0; }

  /* ===== 审核规则配置表格 ===== */
  .audit-section {
    background: var(--bg-white); border: 1px solid var(--border-default);
    border-radius: var(--radius-lg); padding: var(--space-5); margin-bottom: var(--space-6);
  }
  .audit-section-title {
    font-size: 15px; font-weight: 700; color: var(--text-primary);
    margin-bottom: var(--space-4); display: flex; align-items: center; gap: var(--space-2);
  }
  .audit-toolbar {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: var(--space-4); flex-wrap: wrap; gap: var(--space-3);
  }
  .audit-toolbar-left { display: flex; align-items: center; gap: var(--space-2); font-size: 13px; color: var(--text-secondary); }
  .audit-toolbar-left .count { font-weight: 600; color: var(--primary-600); }
  .audit-toolbar-right { display: flex; gap: var(--space-2); }

  .table-scroll-wrapper {
    overflow-x: auto; border: 1px solid var(--border-default); border-radius: var(--radius-md);
  }
  .audit-table {
    width: 100%; border-collapse: collapse; font-size: 13px; min-width: 1200px;
  }
  .audit-table th, .audit-table td {
    padding: var(--space-2) var(--space-3); border-bottom: 1px solid var(--border-light);
    vertical-align: middle; text-align: center; white-space: nowrap;
  }
  .audit-table th {
    background: var(--neutral-50); font-size: 12px; font-weight: 600; color: var(--text-secondary);
    position: sticky; top: 0; z-index: 2;
  }
  .audit-table tbody tr:hover td { background: var(--neutral-50); }
  .audit-table tbody tr:last-child td { border-bottom: none; }

  .audit-table .col-sticky-left {
    position: sticky; left: 0; background: var(--bg-white); z-index: 3;
    border-right: 1px solid var(--border-default);
  }
  .audit-table .col-sticky-left-2 {
    position: sticky; left: 60px; background: var(--bg-white); z-index: 3;
    border-right: 1px solid var(--border-default);
  }
  .audit-table thead .col-sticky-left, .audit-table thead .col-sticky-left-2 {
    background: var(--neutral-50); z-index: 4;
  }

  .audit-table .cell-input {
    width: 100%; padding: var(--space-1) var(--space-2);
    border: 1px solid transparent; border-radius: var(--radius-sm);
    font-size: 13px; font-family: inherit; background: transparent; outline: none; color: var(--text-primary); text-align: center;
  }
  .audit-table .cell-input:hover { border-color: var(--border-default); }
  .audit-table .cell-input:focus {
    border-color: var(--primary-500); background: var(--bg-white); box-shadow: 0 0 0 2px var(--primary-50);
  }
  .audit-table .cell-input::placeholder { color: var(--text-tertiary); }

  .audit-table .cell-select {
    width: 100%; padding: var(--space-1) var(--space-2);
    border: 1px solid transparent; border-radius: var(--radius-sm);
    font-size: 13px; font-family: inherit; background: transparent; outline: none; color: var(--text-primary); text-align: center; cursor: pointer;
  }
  .audit-table .cell-select:hover { border-color: var(--border-default); }
  .audit-table .cell-select:focus { border-color: var(--primary-500); background: var(--bg-white); box-shadow: 0 0 0 2px var(--primary-50); }

  .dimension-header {
    background: var(--primary-50); color: var(--primary-600); font-weight: 700;
  }
  .sub-header { font-size: 11px; color: var(--text-tertiary); font-weight: 500; }

  .threshold-group { display: flex; flex-direction: column; gap: var(--space-1); align-items: center; }
  .threshold-row { display: flex; align-items: center; gap: var(--space-1); font-size: 12px; }
  .threshold-row label { color: var(--text-tertiary); font-size: 11px; width: 28px; text-align: right; }
  .threshold-row input {
    width: 56px; padding: var(--space-1) var(--space-2);
    border: 1px solid var(--border-default); border-radius: var(--radius-sm);
    font-size: 12px; font-family: inherit; text-align: center; outline: none;
  }
  .threshold-row input:focus { border-color: var(--primary-500); box-shadow: 0 0 0 2px var(--primary-50); }

  .switch-track-sm {
    width: 36px; height: 20px; border-radius: 10px;
    background: var(--neutral-200); position: relative; cursor: pointer;
    transition: background 0.2s; border: none; outline: none; padding: 0;
  }
  .switch-track-sm.is-on { background: var(--success-500); }
  .switch-track-sm.is-on.alert-on { background: var(--warning-500); }
  .switch-thumb-sm {
    width: 16px; height: 16px; border-radius: 50%;
    background: white; position: absolute; top: 2px; left: 2px;
    transition: transform 0.2s; box-shadow: 0 1px 3px rgba(0,0,0,0.2);
  }
  .switch-track-sm.is-on .switch-thumb-sm { transform: translateX(16px); }

  .switch-group { display: flex; flex-direction: column; gap: var(--space-1); align-items: center; }
  .switch-row { display: flex; align-items: center; gap: var(--space-1); font-size: 11px; }
  .switch-row label { color: var(--text-tertiary); width: 28px; text-align: right; }

  .dropdown-wrapper { position: relative; display: inline-block; }
  .dropdown-panel {
    position: absolute; z-index: 200; min-width: 160px; max-width: 240px; max-height: 220px; overflow-y: auto;
    background: var(--bg-white); border: 1px solid var(--border-default);
    border-radius: var(--radius-md); box-shadow: var(--shadow-lg);
    padding: var(--space-2); display: none;
  }
  .dropdown-panel.is-visible { display: block; }
  .dropdown-item {
    display: flex; align-items: center; gap: var(--space-2);
    padding: var(--space-2) var(--space-3); cursor: pointer; border-radius: var(--radius-sm);
    font-size: 13px; transition: background 0.15s;
  }
  .dropdown-item:hover { background: var(--neutral-50); }
  .dropdown-item input[type="checkbox"] { width: 14px; height: 14px; cursor: pointer; margin: 0; flex-shrink: 0; }

  /* ===== 白名单区域（新版） ===== */
  .whitelist-section {
    margin-top: var(--space-8);
    background: var(--bg-white); border: 1px solid var(--border-default);
    border-radius: var(--radius-lg); padding: var(--space-5);
  }
  .whitelist-topbar {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: var(--space-4); flex-wrap: wrap; gap: var(--space-3);
  }
  .whitelist-filters {
    display: flex; align-items: center; gap: var(--space-3); flex: 1;
  }
  .whitelist-search {
    width: 260px; padding: var(--space-2) var(--space-3);
    border: 1px solid var(--border-default); border-radius: var(--radius-md);
    font-size: 13px; font-family: inherit; outline: none;
    transition: all 0.2s; background: var(--bg-white);
  }
  .whitelist-search:focus {
    border-color: var(--primary-500); box-shadow: 0 0 0 3px var(--primary-50);
  }
  .whitelist-search::placeholder { color: var(--text-tertiary); }
  .whitelist-actions {
    display: flex; gap: var(--space-2);
  }

  /* 批量操作栏 */
  .batch-bar {
    display: flex; align-items: center; gap: var(--space-3);
    padding: var(--space-2) var(--space-4);
    background: var(--neutral-50); border-radius: var(--radius-md);
    margin-bottom: var(--space-3); font-size: 13px;
  }
  .batch-bar .checkbox {
    width: 16px; height: 16px; cursor: pointer;
  }
  .batch-bar label { cursor: pointer; color: var(--text-secondary); }
  .batch-bar .btn-sm { padding: var(--space-1) var(--space-3); }

  /* 白名单表格 */
  .whitelist-table {
    width: 100%; border-collapse: collapse; font-size: 13px;
  }
  .whitelist-table th {
    text-align: left; padding: var(--space-3) var(--space-4);
    font-size: 12px; font-weight: 600; color: var(--text-secondary);
    background: var(--neutral-50); border-bottom: 1px solid var(--border-default);
    white-space: nowrap;
  }
  .whitelist-table td {
    padding: var(--space-2) var(--space-4);
    border-bottom: 1px solid var(--border-light);
    vertical-align: middle;
  }
  .whitelist-table tr:hover td { background: var(--neutral-50); }
  .whitelist-table .cell-input {
    width: 100%; padding: var(--space-1) var(--space-2);
    border: 1px solid transparent; border-radius: var(--radius-sm);
    font-size: 13px; font-family: inherit; background: transparent;
    outline: none; color: var(--text-primary);
  }
  .whitelist-table .cell-input:hover { border-color: var(--border-default); }
  .whitelist-table .cell-input:focus {
    border-color: var(--primary-500); background: var(--bg-white);
    box-shadow: 0 0 0 2px var(--primary-50);
  }
  .whitelist-table .cell-input::placeholder { color: var(--text-tertiary); }
  .whitelist-table .cell-time {
    font-size: 12px; color: var(--text-tertiary); white-space: nowrap;
  }
  .whitelist-table .cell-actions { text-align: center; width: 60px; }
  .whitelist-table .row-checkbox {
    width: 16px; height: 16px; cursor: pointer;
  }
  .whitelist-empty-row td {
    text-align: center; padding: var(--space-8); color: var(--text-tertiary);
  }
  .expire-soon { color: var(--warning-600); font-weight: 600; }
  .expire-over { color: var(--danger-500); }

  /* 已过期区域 */
  .expired-section {
    margin-top: var(--space-5);
    border-top: 1px dashed var(--border-default); padding-top: var(--space-4);
  }
  .expired-header {
    display: flex; align-items: center; gap: var(--space-2);
    cursor: pointer; user-select: none; color: var(--text-secondary);
    font-size: 14px; font-weight: 600; padding: var(--space-2) 0;
  }
  .expired-header:hover { color: var(--text-primary); }
  .expired-toggle {
    transition: transform 0.2s; color: var(--text-tertiary);
  }
  .expired-toggle.is-expanded { transform: rotate(90deg); }
  .expired-count {
    font-size: 12px; color: var(--text-tertiary); font-weight: 500;
    background: var(--neutral-100); padding: 2px 8px; border-radius: var(--radius-sm);
  }
  .expired-body { display: none; margin-top: var(--space-3); }
  .expired-body.is-expanded { display: block; }
  .expired-hint {
    font-size: 12px; color: var(--text-tertiary); margin-top: var(--space-3);
    display: flex; align-items: center; gap: var(--space-1);
  }

  /* ===== 弹窗 ===== */
  .modal-overlay {
    position: fixed; inset: 0; background: rgba(15, 23, 42, 0.5);
    display: none; align-items: center; justify-content: center;
    z-index: 1000; backdrop-filter: blur(4px);
  }
  .modal-overlay.is-visible { display: flex; }
  .modal-box {
    background: var(--bg-white); border-radius: var(--radius-lg);
    box-shadow: var(--shadow-lg); width: 480px; max-width: 90vw;
    animation: modalIn 0.2s ease-out;
  }
  .modal-box.wide { width: 560px; }
  @keyframes modalIn {
    from { opacity: 0; transform: translateY(-20px) scale(0.96); }
    to { opacity: 1; transform: translateY(0) scale(1); }
  }
  .modal-header {
    display: flex; align-items: center; justify-content: space-between;
    padding: var(--space-5); border-bottom: 1px solid var(--border-light);
  }
  .modal-title {
    font-size: 16px; font-weight: 700; display: flex; align-items: center; gap: var(--space-2);
  }
  .modal-body { padding: var(--space-5); }
  .modal-footer {
    display: flex; justify-content: flex-end; gap: var(--space-3);
    padding: var(--space-4) var(--space-5);
    border-top: 1px solid var(--border-light);
  }
  .password-input {
    width: 100%; padding: var(--space-3) var(--space-4);
    border: 1px solid var(--border-default); border-radius: var(--radius-md);
    font-size: 14px; font-family: inherit; outline: none;
    transition: all 0.2s; letter-spacing: 2px;
  }
  .password-input:focus {
    border-color: var(--primary-500); box-shadow: 0 0 0 3px var(--primary-50);
  }
  .modal-hint {
    font-size: 12px; color: var(--text-tertiary); margin-top: var(--space-3);
    display: flex; align-items: center; gap: var(--space-1);
  }
  .modal-alert {
    display: flex; align-items: flex-start; gap: var(--space-3);
    padding: var(--space-3) var(--space-4); background: var(--warning-50);
    border: 1px solid var(--warning-50); border-radius: var(--radius-md);
    margin-bottom: var(--space-4);
  }
  .modal-alert-text { font-size: 13px; color: var(--text-secondary); line-height: 1.5; }
  .modal-alert-text strong { color: var(--warning-600); }

  /* 快捷过期按钮 */
  .expire-quick {
    display: flex; gap: var(--space-2); margin-top: var(--space-2);
  }
  .expire-quick-btn {
    padding: var(--space-1) var(--space-3); border-radius: var(--radius-sm);
    font-size: 12px; font-weight: 500; cursor: pointer; border: 1px solid var(--border-default);
    background: var(--bg-white); color: var(--text-secondary); transition: all 0.2s;
  }
  .expire-quick-btn:hover { border-color: var(--primary-300); color: var(--primary-600); }
  .expire-quick-btn.is-active {
    background: var(--primary-50); color: var(--primary-600); border-color: var(--primary-300);
  }

  /* 通用 */
  .text-danger { color: var(--danger-500); }
  .text-success { color: var(--success-500); }
  .text-warning { color: var(--warning-600); }
  .mb-0 { margin-bottom: 0 !important; }
  .mt-2 { margin-top: var(--space-2) !important; }
  .flex { display: flex; }
  .items-center { align-items: center; }
  .gap-2 { gap: var(--space-2); }
</style>
</head>
<body>

<div class="page-header">
  <div class="page-title">审核规则配置</div>
  <div class="page-desc">配置任务审核的检查规则、自动化拦截策略与白名单。</div>
</div>

<!-- Tab切换 -->
<div class="tab-container">
  <div class="tab-list">
    <button class="tab-button is-active" onclick="switchTab('manual')" id="tabManual">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
      人工审核规则
    </button>
    <button class="tab-button" onclick="switchTab('auto')" id="tabAuto">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v4"></path><path d="M12 18v4"></path><path d="M4.93 4.93l2.83 2.83"></path><path d="M16.24 16.24l2.83 2.83"></path><path d="M2 12h4"></path><path d="M18 12h4"></path><path d="M4.93 19.07l2.83-2.83"></path><path d="M16.24 7.76l2.83-2.83"></path></svg>
      自动化审核规则
    </button>
  </div>
</div>

<!-- 人工审核规则内容 -->
<div class="tab-content is-active" id="contentManual">
  <div class="toolbar">
    <div class="toolbar-left">
      <span>共 <span class="count" id="ruleCount">3</span> 条规则题目（含 <span class="count" id="cascadeCount">1</span> 条级联子题）</span>
    </div>
    <button class="btn btn-primary" onclick="addNewRule()">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg> 新增规则题目
    </button>
  </div>
  <div class="rule-list" id="ruleList"></div>
  <div class="divider"></div>
  <div class="history-section">
    <div class="section-header"><div class="section-title">规则编制记录</div></div>
    <div class="history-list">
      <div class="history-item">
        <div class="history-avatar">张</div>
        <div class="history-content">
          <div class="history-action">配置级联规则：<strong>审核拦截 → 拦截项</strong></div>
          <div class="history-meta">张伟 · 编制人</div>
        </div>
        <div class="history-time">2026-05-12 16:45</div>
      </div>
      <div class="history-item">
        <div class="history-avatar">李</div>
        <div class="history-content">
          <div class="history-action">新增审核结论题目</div>
          <div class="history-meta">李军 · 编制人</div>
        </div>
        <div class="history-time">2026-05-12 14:20</div>
      </div>
      <div class="history-item">
        <div class="history-avatar">张</div>
        <div class="history-content">
          <div class="history-action">新增检查项题目</div>
          <div class="history-meta">张伟 · 编制人</div>
        </div>
        <div class="history-time">2026-05-12 10:00</div>
      </div>
    </div>
  </div>
</div>

<!-- 自动化审核规则内容 -->
<div class="tab-content" id="contentAuto">

  <!-- 审核规则配置 -->
  <div class="audit-section">
    <div class="audit-section-title">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
      审核规则配置
    </div>
    <div class="audit-toolbar">
      <div class="audit-toolbar-left">
        <span>共 <span class="count" id="auditRuleCount">3</span> 条审核规则</span>
      </div>
      <div class="audit-toolbar-right" id="auditToolbarActions">
        <button class="btn btn-primary btn-sm" onclick="addAuditRule()">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
          新增规则
        </button>
        <button class="btn btn-ghost btn-sm" id="btnEnterEdit" onclick="enterEditMode()">进入编辑</button>
        <button class="btn btn-primary btn-sm" id="btnSaveAll" style="display:none;" onclick="showSaveModal()">保存全部</button>
        <button class="btn btn-ghost btn-sm" id="btnCancelEdit" style="display:none;" onclick="cancelEditMode()">取消编辑</button>
      </div>
    </div>
    <div class="table-scroll-wrapper">
      <table class="audit-table" id="auditTable">
        <thead>
          <tr>
            <th class="col-sticky-left" style="width:60px;">规则ID</th>
            <th class="col-sticky-left-2" style="width:80px;">数据源</th>
            <th>工作空间</th>
            <th>项目</th>
            <th>性质</th>
            <th>类型</th>
            <th>子类型</th>
            <th colspan="4" class="dimension-header">卡数限制</th>
            <th colspan="4" class="dimension-header">运行天数</th>
            <th colspan="4" class="dimension-header">训练频次</th>
            <th colspan="4" class="dimension-header">GPU利用率</th>
            <th style="width:80px;">操作</th>
          </tr>
          <tr>
            <th class="col-sticky-left"></th>
            <th class="col-sticky-left-2"></th>
            <th></th><th></th><th></th><th></th><th></th>
            <th class="sub-header">人工阈值</th><th class="sub-header">自动阈值</th><th class="sub-header">预警</th><th class="sub-header">拦截</th>
            <th class="sub-header">人工阈值</th><th class="sub-header">自动阈值</th><th class="sub-header">预警</th><th class="sub-header">拦截</th>
            <th class="sub-header">人工阈值</th><th class="sub-header">自动阈值</th><th class="sub-header">预警</th><th class="sub-header">拦截</th>
            <th class="sub-header">人工阈值</th><th class="sub-header">自动阈值</th><th class="sub-header">预警</th><th class="sub-header">拦截</th>
            <th></th>
          </tr>
        </thead>
        <tbody id="auditTableBody"></tbody>
      </table>
    </div>
  </div>

  <!-- 白名单区域 -->
  <div class="whitelist-section">
    <div class="whitelist-topbar">
      <div class="audit-section-title">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        白名单配置
      </div>
      <div class="whitelist-actions">
        <button class="btn btn-primary btn-sm" onclick="openAddWhitelistModal()">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
          新增
        </button>
      </div>
    </div>

    <div class="whitelist-filters" style="margin-bottom: var(--space-3);">
      <input type="text" class="whitelist-search" id="whitelistSearch" placeholder="搜索任务名称、备注..." oninput="renderWhitelist()">
    </div>

    <!-- 当前有效白名单 -->
    <div id="whitelistActiveArea"></div>

    <!-- 已过期历史 -->
    <div class="expired-section">
      <div class="expired-header" onclick="toggleExpiredSection()">
        <svg class="expired-toggle" id="expiredToggleIcon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
        <span>已过期白名单</span>
        <span class="expired-count" id="expiredCountBadge">0</span>
      </div>
      <div class="expired-body" id="expiredBody">
        <div id="whitelistExpiredArea"></div>
        <div class="expired-hint">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>
          已过期任务将不再受白名单保护，会自动被自动化规则拦截
        </div>
      </div>
    </div>
  </div>
</div>

<!-- 密码验证弹窗 -->
<div class="modal-overlay" id="passwordModal">
  <div class="modal-box">
    <div class="modal-header">
      <div class="modal-title">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--warning-500)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
        安全验证
      </div>
      <button class="btn btn-ghost btn-icon btn-sm" onclick="closePasswordModal()">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>
    <div class="modal-body">
      <div class="modal-alert">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--warning-500)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
        <div class="modal-alert-text">
          您正在开启<strong id="modalActionType">拦截</strong>功能<br>
          规则：<strong id="modalRuleName">--</strong>
        </div>
      </div>
      <label class="form-label">请输入管理员密码</label>
      <input type="password" class="password-input" id="passwordInput" placeholder="输入密码" onkeydown="if(event.key==='Enter')confirmPassword()">
      <div class="modal-hint">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>
        每次开启拦截或告警功能均需验证密码
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" onclick="closePasswordModal()">取消</button>
      <button class="btn btn-primary" onclick="confirmPassword()">确认开启</button>
    </div>
  </div>
</div>

<!-- 新增白名单弹窗 -->
<div class="modal-overlay" id="addWhitelistModal">
  <div class="modal-box">
    <div class="modal-header">
      <div class="modal-title">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--primary-600)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
        新增白名单
      </div>
      <button class="btn btn-ghost btn-icon btn-sm" onclick="closeAddWhitelistModal()">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>
    <div class="modal-body">
      <div class="form-section">
        <label class="form-label">任务名称 <span class="required">*</span></label>
        <input type="text" class="input" id="wlTaskId" placeholder="如：TASK-201">
      </div>
      <div class="form-section">
        <label class="form-label">过期时间 <span class="required">*</span></label>
        <input type="datetime-local" class="input" id="wlExpireAt">
        <div class="expire-quick">
          <button type="button" class="expire-quick-btn" onclick="setExpireQuick(7)">7天后</button>
          <button type="button" class="expire-quick-btn" onclick="setExpireQuick(30)">30天后</button>
          <button type="button" class="expire-quick-btn" onclick="setExpireQuick(90)">90天后</button>
          <button type="button" class="expire-quick-btn" onclick="setExpireQuick(365)">1年后</button>
        </div>
      </div>
      <div class="form-section" style="margin-bottom:0;">
        <label class="form-label">备注</label>
        <input type="text" class="input" id="wlRemark" placeholder="选填">
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" onclick="closeAddWhitelistModal()">取消</button>
      <button class="btn btn-primary" onclick="confirmAddWhitelist()">确认添加</button>
    </div>
  </div>
</div>

<script>
// ===================== SVG 图标 =====================
const icons = {
  circle: '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle></svg>',
  square: '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"></rect></svg>',
  circleDot: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="4"></circle></svg>',
  checkSquare: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 11l3 3L22 4"></path><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"></path></svg>',
  pencil: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 3a2.85 2.83 0 0 1 4 4L7.5 20.5 2 22l1.5-5.5Z"></path></svg>',
  trash2: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="3 6 5 6 21 6"></polyline><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path></svg>',
  plus: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>',
  x: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>',
  gripVertical: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="12" r="1"></circle><circle cx="9" cy="5" r="1"></circle><circle cx="9" cy="19" r="1"></circle><circle cx="15" cy="12" r="1"></circle><circle cx="15" cy="5" r="1"></circle><circle cx="15" cy="19" r="1"></circle></svg>',
  link: '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg>',
  unlink: '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m5 11 4-7"></path><path d="m19 13-4 7"></path><path d="M2 11h20"></path><path d="m2 13 4-7"></path><path d="m22 13-4 7"></path><path d="m7 18-5-7"></path><path d="m11 6 4 7"></path></svg>',
  gitBranch: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="6" y1="3" x2="6" y2="15"></line><circle cx="18" cy="6" r="3"></circle><circle cx="6" cy="18" r="3"></circle><path d="M18 9a9 9 0 0 1-9 9"></path></svg>',
  chevronRight: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>',
  bell: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"></path><path d="M13.73 21a2 2 0 0 1-3.46 0"></path></svg>',
  shield: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>',
  clock: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>',
  monitor: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>',
  layers: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>'
};

// ===================== 人工审核规则（原有逻辑保留） =====================
let rules = [
  {
    id: 1, category: 'check', type: 'checkbox',
    options: [
      { id: 'c1_1', label: '重启次数大于3次', remark: '24小时内任务重启超过3次' },
      { id: 'c1_2', label: '存在重复任务', remark: '检测到与该任务同名或同配置的重复提交' },
      { id: 'c1_3', label: '任务hung住', remark: '任务无响应超过阈值时长' },
      { id: 'c1_4', label: '有效任务', remark: '检查项未命中，任务运行正常' },
      { id: 'c1_5', label: '训练任务GPU利用率低于70%', remark: 'GPU平均利用率不足70%标准' }
    ]
  },
  {
    id: 2, category: 'conclusion', type: 'radio',
    options: [
      { id: 'c2_1', label: '审核通过，任务最终成功', remark: '任务已完成且结果正常' },
      { id: 'c2_2', label: '审核通过，任务最终失败', remark: '任务已结束但执行失败' },
      { id: 'c2_3', label: '审核通过，任务正在排队和运行中', remark: '任务处于正常执行流程' },
      { id: 'c2_4', label: '审核拦截', remark: '任务存在严重问题需拦截', targetRuleId: 3 },
      { id: 'c2_5', label: '拦截时用户未及时停止任务', remark: '已通知用户但未响应' }
    ]
  },
  {
    id: 3, category: 'intercept', type: 'checkbox', parentId: 2, triggerOptionId: 'c2_4',
    options: [
      { id: 'c3_1', label: '强制释放资源', remark: '立即回收该任务占用的GPU资源' },
      { id: 'c3_2', label: '通知用户整改', remark: '发送站内信通知任务负责人' },
      { id: 'c3_3', label: '加入黑名单', remark: '该用户后续任务自动进入人工复核' },
      { id: 'c3_4', label: '降低任务优先级', remark: '将该任务优先级降至最低' }
    ]
  }
];
let editingId = null;
let tempOptionCounter = 0;

const categoryMap = {
  check: { label: '检查项', color: 'var(--primary-600)', bg: 'var(--primary-50)', border: 'var(--primary-100)' },
  conclusion: { label: '审核结论', color: 'var(--success-600)', bg: 'var(--success-50)', border: 'var(--success-100)' },
  intercept: { label: '拦截项', color: 'var(--danger-600)', bg: 'var(--danger-50)', border: 'var(--danger-100)' }
};

function getRootRules() { return rules.filter(r => !r.parentId); }
function getChildRules(parentId) { return rules.filter(r => r.parentId === parentId); }
function getRuleById(id) { return rules.find(r => r.id === id); }

function renderRules() {
  const container = document.getElementById('ruleList');
  const countEl = document.getElementById('ruleCount');
  const cascadeEl = document.getElementById('cascadeCount');
  const rootRules = getRootRules();
  const childRules = rules.filter(r => r.parentId);
  countEl.textContent = rules.length;
  cascadeEl.textContent = childRules.length;

  if (rules.length === 0) {
    container.innerHTML = `
      <div class="empty-state">
        <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="9" y1="15" x2="15" y2="15"></line><line x1="10" y1="9" x2="8" y2="9"></line></svg>
        <p>暂无审核规则题目</p>
        <button class="btn btn-primary" onclick="addNewRule()">创建第一条规则</button>
      </div>`;
    return;
  }
  let html = ''; let number = 1;
  rootRules.forEach(rule => {
    html += renderRuleCard(rule, number++, false);
    getChildRules(rule.id).forEach(child => { html += renderRuleCard(child, number++, true); });
  });
  container.innerHTML = html;
}

function renderRuleCard(rule, number, isChild) {
  const isEditing = editingId === rule.id;
  const cat = categoryMap[rule.category];
  const typeLabel = rule.type === 'radio' ? '单选' : '多选';
  const typeClass = rule.type === 'radio' ? 'tag-radio' : 'tag-checkbox';
  const typeIcon = rule.type === 'radio' ? icons.circle : icons.square;
  if (isEditing) return renderEditForm(rule, number);
  const parentRule = rule.parentId ? getRuleById(rule.parentId) : null;
  const triggerOpt = parentRule ? parentRule.options.find(o => o.id === rule.triggerOptionId) : null;
  return `
    <div class="rule-card ${isChild ? 'is-child' : ''}" data-id="${rule.id}">
      ${isChild ? '<div class="cascade-badge">→</div>' : ''}
      <div class="rule-card-header">
        <div class="rule-number">${number}</div>
        <div class="rule-body">
          <div class="rule-title-row">
            <div class="rule-title" style="color:${cat.color};">${cat.label}</div>
            <div class="rule-type-tag ${typeClass}">${typeIcon} ${typeLabel}</div>
          </div>
          <div class="options-list">
            ${rule.options.map(opt => {
              const target = opt.targetRuleId ? getRuleById(opt.targetRuleId) : null;
              return `
              <div class="option-item ${opt.targetRuleId ? 'is-trigger' : ''}">
                ${typeIcon}
                <div class="option-content">
                  <div class="option-label">${escapeHtml(opt.label)}</div>
                  ${opt.remark ? `<div class="option-remark">${escapeHtml(opt.remark)}</div>` : ''}
                </div>
                ${target ? `<div class="option-cascade-tag">${icons.gitBranch} 级联 ${categoryMap[target.category].label}</div>` : ''}
              </div>`;
            }).join('')}
          </div>
          ${triggerOpt ? `
            <div class="cascade-info">${icons.gitBranch}
              <span>当「${escapeHtml(parentRule.category === 'conclusion' ? '审核结论' : parentRule.category === 'check' ? '检查项' : '拦截项')}」选择「${escapeHtml(triggerOpt.label)}」时，弹出本题</span>
            </div>` : ''}
        </div>
        <div class="rule-actions">
          <button class="btn btn-ghost btn-icon btn-sm" onclick="editRule(${rule.id})" title="编辑">${icons.pencil}</button>
          <button class="btn btn-danger btn-icon btn-sm" onclick="deleteRule(${rule.id})" title="删除">${icons.trash2}</button>
        </div>
      </div>
    </div>`;
}

function renderEditForm(rule, number) {
  const tempId = rule.id;
  return `
    <div class="rule-card is-editing ${rule.parentId ? 'is-child' : ''}" id="editCard_${tempId}">
      ${rule.parentId ? '<div class="cascade-badge">→</div>' : ''}
      <div class="rule-card-header">
        <div class="rule-number">${number}</div>
        <div class="rule-body" style="width:100%;">
          <div class="rule-title" style="margin-bottom:var(--space-4);font-size:15px;font-weight:700;">新增规则题目</div>
          <div class="form-section">
            <label class="form-label">题目分类 <span class="required">*</span></label>
            <div class="category-selector">
              <div class="category-option ${rule.category === 'check' ? 'is-selected' : ''}" onclick="selectCategory('${tempId}', 'check')" style="${rule.category === 'check' ? 'border-color:var(--primary-500);background:var(--primary-50);' : ''}">
                <div class="cat-name" style="color:var(--primary-600);">检查项</div>
                <div class="cat-desc">多选检测任务异常状态</div>
              </div>
              <div class="category-option ${rule.category === 'conclusion' ? 'is-selected' : ''}" onclick="selectCategory('${tempId}', 'conclusion')" style="${rule.category === 'conclusion' ? 'border-color:var(--success-500);background:var(--success-50);' : ''}">
                <div class="cat-name" style="color:var(--success-600);">审核结论</div>
                <div class="cat-desc">单选对任务进行最终判定</div>
              </div>
              <div class="category-option ${rule.category === 'intercept' ? 'is-selected' : ''}" onclick="selectCategory('${tempId}', 'intercept')" style="${rule.category === 'intercept' ? 'border-color:var(--danger-500);background:var(--danger-50);' : ''}">
                <div class="cat-name" style="color:var(--danger-600);">拦截项</div>
                <div class="cat-desc">配置拦截后的处置选项</div>
              </div>
            </div>
            <input type="hidden" id="cat_${tempId}" value="${rule.category || 'check'}">
          </div>
          <div class="form-section">
            <label class="form-label">组件类型 <span class="required">*</span></label>
            <div class="type-selector">
              <div class="type-option ${rule.type === 'radio' ? 'is-selected' : ''}" onclick="selectType('${tempId}', 'radio')" style="${rule.type === 'radio' ? 'border-color:var(--primary-500);background:var(--primary-50);' : ''}">
                ${icons.circleDot}<div class="type-name">单选</div><div class="type-desc">只能选择一个选项</div>
              </div>
              <div class="type-option ${rule.type === 'checkbox' ? 'is-selected' : ''}" onclick="selectType('${tempId}', 'checkbox')" style="${rule.type === 'checkbox' ? 'border-color:var(--success-500);background:var(--success-50);' : ''}">
                ${icons.checkSquare}<div class="type-name">多选</div><div class="type-desc">可以选择多个选项</div>
              </div>
            </div>
            <input type="hidden" id="type_${tempId}" value="${rule.type || 'checkbox'}">
          </div>
          <div class="form-section">
            <label class="form-label">选项设置 <span class="required">*</span></label>
            <div class="form-hint">每个选项可配置补充说明；点击「触发级联」可选择要关联到的下级题目</div>
            <div class="options-editor" id="options_${tempId}">
              ${(rule.options || []).map(opt => renderOptionEditRow(tempId, opt)).join('')}
            </div>
            <button class="btn btn-ghost btn-sm" style="margin-top:var(--space-2);color:var(--primary-600);border-color:var(--primary-100);background:var(--primary-50);" onclick="addOption('${tempId}')">${icons.plus} 添加选项</button>
          </div>
          <div class="form-actions">
            <button class="btn btn-ghost" onclick="cancelEdit()">取消</button>
            <button class="btn btn-primary" onclick="saveRule('${tempId}')">保存</button>
          </div>
        </div>
      </div>
    </div>`;
}

function renderOptionEditRow(tempId, opt) {
  const optId = opt ? opt.id : '';
  const hasCascade = opt && opt.targetRuleId;
  const availableTargets = rules.filter(r => r.id !== tempId);
  return `
    <div class="option-edit-row ${hasCascade ? 'is-trigger-row' : ''}" data-opt-id="${optId}" id="optRow_${tempId}_${optId}">
      <div class="option-edit-main">
        <div class="option-drag-handle">${icons.gripVertical}</div>
        <input type="text" class="input" value="${opt ? escapeHtml(opt.label) : ''}" placeholder="选项名称" id="optLabel_${tempId}_${optId}">
        <button class="btn btn-ghost btn-icon btn-sm" onclick="removeOption('${tempId}', '${optId}')" title="删除">${icons.x}</button>
      </div>
      <div class="option-edit-remark" style="display:flex;align-items:center;gap:var(--space-2);padding-left:32px;">
        <input type="text" class="input" style="flex:1;font-size:13px;color:var(--text-secondary);background:var(--neutral-50);" value="${opt && opt.remark ? escapeHtml(opt.remark) : ''}" placeholder="补充说明（选填）" id="optRemark_${tempId}_${optId}">
      </div>
      <div class="option-edit-actions" style="display:flex;align-items:center;gap:var(--space-2);padding-left:32px;margin-top:var(--space-1);">
        <button class="btn btn-sm ${hasCascade ? 'btn-danger' : 'btn-ghost'}" style="font-size:12px;padding:4px 8px;${hasCascade ? 'background:var(--danger-50);color:var(--danger-600);border-color:var(--danger-200);' : 'background:transparent;color:var(--text-tertiary);border-color:var(--border-default);'}" onclick="toggleCascade('${tempId}', '${optId}')" id="optCascadeBtn_${tempId}_${optId}">
          ${hasCascade ? icons.link : icons.unlink} ${hasCascade ? '已触发级联' : '触发级联'}
        </button>
        <div style="flex:1;${hasCascade ? 'display:block;' : 'display:none;'}" id="optCascadeSelect_${tempId}_${optId}">
          <select class="select" style="font-size:13px;padding:var(--space-1) var(--space-3);padding-right:28px;background-position:right 8px center;" id="optTarget_${tempId}_${optId}">
            <option value="">选择要级联到的题目</option>
            ${availableTargets.map(t => `<option value="${t.id}" ${opt && opt.targetRuleId === t.id ? 'selected' : ''}>${escapeHtml(categoryMap[t.category].label)}${t.parentId ? '（级联子题）' : ''}</option>`).join('')}
            <option value="__new__">+ 新建级联子题</option>
          </select>
        </div>
      </div>
    </div>`;
}

function selectCategory(tempId, cat) {
  document.getElementById(`cat_${tempId}`).value = cat;
  const opts = document.getElementById(`editCard_${tempId}`).querySelectorAll('.category-option');
  opts.forEach(el => { el.classList.remove('is-selected'); el.style = ''; });
  event.currentTarget.classList.add('is-selected');
  const colors = { check: ['var(--primary-500)', 'var(--primary-50)'], conclusion: ['var(--success-500)', 'var(--success-50)'], intercept: ['var(--danger-500)', 'var(--danger-50)'] };
  event.currentTarget.style = `border-color:${colors[cat][0]};background:${colors[cat][1]};`;
}
function selectType(tempId, type) {
  document.getElementById(`type_${tempId}`).value = type;
  const opts = document.getElementById(`editCard_${tempId}`).querySelectorAll('.type-option');
  opts.forEach(el => { el.classList.remove('is-selected'); el.style = ''; });
  event.currentTarget.classList.add('is-selected');
  event.currentTarget.style = 'border-color:var(--primary-500);background:var(--primary-50);';
}
function addOption(tempId) {
  const container = document.getElementById(`options_${tempId}`);
  const optId = 'temp_' + (++tempOptionCounter);
  const div = document.createElement('div');
  div.innerHTML = renderOptionEditRow(tempId, { id: optId, label: '', remark: '' });
  container.appendChild(div.firstElementChild);
  document.getElementById(`optLabel_${tempId}_${optId}`).focus();
}
function removeOption(tempId, optId) { const row = document.getElementById(`optRow_${tempId}_${optId}`); if (row) row.remove(); }
function toggleCascade(tempId, optId) {
  const btn = document.getElementById(`optCascadeBtn_${tempId}_${optId}`);
  const selectWrap = document.getElementById(`optCascadeSelect_${tempId}_${optId}`);
  const row = document.getElementById(`optRow_${tempId}_${optId}`);
  const isActive = btn.textContent.includes('已触发');
  if (isActive) {
    btn.innerHTML = icons.unlink + ' 触发级联';
    btn.style = 'background:transparent;color:var(--text-tertiary);border-color:var(--border-default);';
    selectWrap.style.display = 'none';
    row.classList.remove('is-trigger-row');
    document.getElementById(`optTarget_${tempId}_${optId}`).value = '';
  } else {
    btn.innerHTML = icons.link + ' 已触发级联';
    btn.style = 'background:var(--danger-50);color:var(--danger-600);border-color:var(--danger-200);';
    selectWrap.style.display = 'block';
    row.classList.add('is-trigger-row');
  }
}
function addNewRule() {
  if (editingId !== null) return;
  editingId = 'new_' + Date.now();
  rules.push({ id: editingId, category: 'check', type: 'checkbox', options: [], parentId: null, triggerOptionId: null });
  renderRules();
  setTimeout(() => { const card = document.getElementById(`editCard_${editingId}`); if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' }); }, 50);
}
function editRule(id) { editingId = id; renderRules(); setTimeout(() => { const card = document.getElementById(`editCard_${id}`); if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' }); }, 50); }
function cancelEdit() {
  if (typeof editingId === 'string' && editingId.startsWith('new')) { rules = rules.filter(r => r.id !== editingId); }
  editingId = null; renderRules();
}
function saveRule(tempId) {
  const category = document.getElementById(`cat_${tempId}`).value;
  const type = document.getElementById(`type_${tempId}`).value;
  const optionRows = document.getElementById(`options_${tempId}`).querySelectorAll('.option-edit-row');
  const options = [];
  optionRows.forEach(row => {
    const optId = row.dataset.optId;
    const label = document.getElementById(`optLabel_${tempId}_${optId}`).value.trim();
    const remark = document.getElementById(`optRemark_${tempId}_${optId}`).value.trim();
    const targetSelect = document.getElementById(`optTarget_${tempId}_${optId}`);
    const targetRuleId = targetSelect && targetSelect.value && targetSelect.value !== '__new__' ? parseInt(targetSelect.value) : null;
    if (label) options.push({ id: optId.startsWith('temp_') ? 'o_' + Date.now() + '_' + Math.random().toString(36).substr(2, 5) : optId, label, remark, targetRuleId: targetRuleId || null });
  });
  if (options.length < 2) { alert('至少需要设置 2 个选项'); return; }
  let parentId = null, triggerOptionId = null;
  rules.forEach(r => { r.options.forEach(o => { if (o.targetRuleId && (typeof tempId === 'string' ? false : o.targetRuleId === parseInt(tempId))) { parentId = r.id; triggerOptionId = o.id; } }); });
  if (typeof tempId === 'string' && tempId.startsWith('new')) {
    const newId = Math.max(...rules.map(r => typeof r.id === 'number' ? r.id : 0), 0) + 1;
    rules = rules.filter(r => r.id !== tempId);
    rules.push({ id: newId, category, type, options, parentId, triggerOptionId });
  } else {
    const rule = rules.find(r => r.id === parseInt(tempId));
    if (rule) { rule.category = category; rule.type = type; rule.options = options; rule.parentId = parentId; rule.triggerOptionId = triggerOptionId; }
  }
  editingId = null; renderRules();
}
function deleteRule(id) {
  if (!confirm('确定删除？含级联子题将一并删除。')) return;
  const idsToDelete = new Set();
  function collect(rid) { idsToDelete.add(rid); rules.filter(r => r.parentId === rid).forEach(r => collect(r.id)); }
  collect(id);
  rules.forEach(r => { r.options.forEach(o => { if (idsToDelete.has(o.targetRuleId)) o.targetRuleId = null; }); });
  rules = rules.filter(r => !idsToDelete.has(r.id));
  if (editingId === id) editingId = null;
  renderRules();
}

// ===================== 审核规则配置表格 =====================

const DATA_SOURCE_MAP = {
  '超算': ['f3-test', 'aic', 'dcp1', 'dcp2', 'ard-ws1', 'ard-ws2', 'ard-ws3', 'atc-ws1', 'atc-ws2', 'atc-ws3', 'ued-ws1', 'ued-ws2', 'irc-ws1', 'irc-ws2', 'irc-ws3'],
  '阿里云': ['wulan_e2e_training', 'learning_e2e_training', 'pai_dlc', 'world_model']
};

const PROJECT_OPTIONS = ['e2e', 'ARLP', 'vla', 'wm', 'd2d', 'cls'];
const NATURE_OPTIONS = ['Re', 'Exp', 'rabt'];
const TYPE_OPTIONS = ['Pre', 'SFT', 'RL', 'FT', 'Eval', 'Distill', 'Test'];
const SUBTYPE_OPTIONS = ['od', 'map', 'lane', 'pnp', 'occ', 'rl-ccs', 'vgm', 'lpcg', 'db', 'planning', 'prediction-all', 'mtl', 'dc', 'lr', 'lrsp', 'LRAdaln', 'mutilsendor', 'longvideo', 'longtrail', 'lidargen', 'control', 'lon', 'lat', 'int', 'rl-lat', 'rl-lon', 'lc'];

const DIMENSIONS = [
  { key: 'cardLimit', name: '卡数限制', unit: '卡' },
  { key: 'runDays', name: '运行天数', unit: '天' },
  { key: 'trainFreq', name: '训练频次', unit: '次/周' },
  { key: 'gpuUtil', name: 'GPU利用率', unit: '%' }
];

let auditRules = [
  { id: 'R-001', dataSource: '超算', workspace: 'f3-test', project: 'e2e', nature: 'Re', type: 'Pre', subType: 'od',
    thresholds: { cardLimit: { manual: 8, auto: 16 }, runDays: { manual: 3, auto: 7 }, trainFreq: { manual: 2, auto: 5 }, gpuUtil: { manual: 60, auto: 40 } },
    switches: { cardLimit: { alert: true, block: false }, runDays: { alert: true, block: true }, trainFreq: { alert: false, block: false }, gpuUtil: { alert: true, block: false } } },
  { id: 'R-002', dataSource: '阿里云', workspace: 'wulan_e2e_training', project: 'ARLP', nature: 'Exp', type: 'SFT', subType: 'map',
    thresholds: { cardLimit: { manual: 4, auto: 8 }, runDays: { manual: 5, auto: 14 }, trainFreq: { manual: 3, auto: 7 }, gpuUtil: { manual: 70, auto: 50 } },
    switches: { cardLimit: { alert: true, block: true }, runDays: { alert: true, block: false }, trainFreq: { alert: true, block: false }, gpuUtil: { alert: false, block: false } } },
  { id: 'R-003', dataSource: '超算', workspace: 'aic', project: 'vla', nature: 'rabt', type: 'RL', subType: 'lane',
    thresholds: { cardLimit: { manual: 16, auto: 32 }, runDays: { manual: 7, auto: 30 }, trainFreq: { manual: 1, auto: 3 }, gpuUtil: { manual: 50, auto: 30 } },
    switches: { cardLimit: { alert: false, block: true }, runDays: { alert: true, block: true }, trainFreq: { alert: false, block: false }, gpuUtil: { alert: true, block: true } } }
];

let auditEditMode = false;
let auditPendingSwitch = null;
let activeDropdown = null;

function switchTab(tab) {
  document.getElementById('tabManual').classList.toggle('is-active', tab === 'manual');
  document.getElementById('tabAuto').classList.toggle('is-active', tab === 'auto');
  document.getElementById('contentManual').classList.toggle('is-active', tab === 'manual');
  document.getElementById('contentAuto').classList.toggle('is-active', tab === 'auto');
  if (tab === 'auto') { renderAuditTable(); renderWhitelist(); }
}

function renderAuditTable() {
  const tbody = document.getElementById('auditTableBody');
  const countEl = document.getElementById('auditRuleCount');
  countEl.textContent = auditRules.length;
  if (auditRules.length === 0) {
    tbody.innerHTML = `<tr><td colspan="24" style="text-align:center;padding:var(--space-8);color:var(--text-tertiary);">暂无审核规则，点击「新增规则」添加</td></tr>`;
    return;
  }
  tbody.innerHTML = auditRules.map((rule, idx) => renderAuditRow(rule, idx)).join('');
}

function renderAuditRow(rule, idx) {
  const isEdit = auditEditMode;
  let html = `<tr data-idx="${idx}">`;
  html += `<td class="col-sticky-left"><span style="font-weight:700;color:var(--primary-600);">${escapeHtml(rule.id)}</span></td>`;
  html += `<td class="col-sticky-left-2">${renderField('dataSource', rule.dataSource, idx, isEdit)}</td>`;
  html += `<td>${renderField('workspace', rule.workspace, idx, isEdit)}</td>`;
  html += `<td>${renderField('project', rule.project, idx, isEdit)}</td>`;
  html += `<td>${renderField('nature', rule.nature, idx, isEdit)}</td>`;
  html += `<td>${renderField('type', rule.type, idx, isEdit)}</td>`;
  html += `<td>${renderField('subType', rule.subType, idx, isEdit)}</td>`;
  DIMENSIONS.forEach(dim => {
    const t = rule.thresholds[dim.key];
    const s = rule.switches[dim.key];
    if (isEdit) {
      html += `<td><div class="threshold-row"><label>人工</label><input type="number" value="${t.manual}" onchange="updateThreshold(${idx}, '${dim.key}', 'manual', this.value)"></div></td>`;
      html += `<td><div class="threshold-row"><label>自动</label><input type="number" value="${t.auto}" onchange="updateThreshold(${idx}, '${dim.key}', 'auto', this.value)"></div></td>`;
      html += `<td><div class="switch-row"><label>预警</label><button class="switch-track-sm ${s.alert ? 'is-on alert-on' : ''}" onclick="updateSwitch(${idx}, '${dim.key}', 'alert', ${!s.alert})"><div class="switch-thumb-sm"></div></button></div></td>`;
      html += `<td><div class="switch-row"><label>拦截</label><button class="switch-track-sm ${s.block ? 'is-on' : ''}" onclick="handleBlockSwitch(${idx}, '${dim.key}', ${!s.block})"><div class="switch-thumb-sm"></div></button></div></td>`;
    } else {
      html += `<td><div class="threshold-row"><label>人工</label><span style="font-weight:600;">${t.manual}</span></div></td>`;
      html += `<td><div class="threshold-row"><label>自动</label><span style="font-weight:600;">${t.auto}</span></div></td>`;
      html += `<td><div class="switch-row"><label>预警</label><button class="switch-track-sm ${s.alert ? 'is-on alert-on' : ''}" disabled><div class="switch-thumb-sm"></div></button></div></td>`;
      html += `<td><div class="switch-row"><label>拦截</label><button class="switch-track-sm ${s.block ? 'is-on' : ''}" disabled><div class="switch-thumb-sm"></div></button></div></td>`;
    }
  });
  html += `<td>${renderActions(idx, isEdit)}</td>`;
  html += `</tr>`;
  return html;
}

function renderField(field, value, idx, isEdit) {
  if (!isEdit) return `<span style="font-weight:500;">${escapeHtml(value)}</span>`;
  let options = [];
  if (field === 'dataSource') options = Object.keys(DATA_SOURCE_MAP);
  else if (field === 'project') options = PROJECT_OPTIONS;
  else if (field === 'nature') options = NATURE_OPTIONS;
  else if (field === 'type') options = TYPE_OPTIONS;
  else if (field === 'subType') options = SUBTYPE_OPTIONS;
  else if (field === 'workspace') {
    const ds = auditRules[idx].dataSource;
    options = DATA_SOURCE_MAP[ds] || [];
  }
  if (options.length > 0) {
    return `<select class="cell-select" onchange="updateAuditField(${idx}, '${field}', this.value)">${options.map(o => `<option value="${escapeHtml(o)}" ${o === value ? 'selected' : ''}>${escapeHtml(o)}</option>`).join('')}</select>`;
  }
  return `<input type="text" class="cell-input" value="${escapeHtml(value)}" onchange="updateAuditField(${idx}, '${field}', this.value)">`;
}

function renderActions(idx, isEdit) {
  return `<button class="btn btn-danger btn-icon btn-sm" onclick="deleteAuditRule(${idx})" title="删除">${icons.trash2}</button>`;
}

function updateAuditField(idx, field, value) {
  auditRules[idx][field] = value;
  if (field === 'dataSource') {
    auditRules[idx].workspace = (DATA_SOURCE_MAP[value] || [])[0] || '';
    renderAuditTable();
  }
}

function updateThreshold(idx, dim, type, value) {
  const v = parseFloat(value);
  auditRules[idx].thresholds[dim][type] = isNaN(v) ? 0 : v;
}

function updateSwitch(idx, dim, type, turnOn) {
  if (type === 'block' && turnOn) {
    auditPendingSwitch = { idx, dim, type, turnOn };
    document.getElementById('modalActionType').textContent = '拦截';
    document.getElementById('modalRuleName').textContent = auditRules[idx].id;
    document.getElementById('passwordInput').value = '';
    document.getElementById('passwordModal').classList.add('is-visible');
    setTimeout(() => document.getElementById('passwordInput').focus(), 100);
    return;
  }
  auditRules[idx].switches[dim][type] = turnOn;
  renderAuditTable();
}

function handleBlockSwitch(idx, dim, turnOn) {
  updateSwitch(idx, dim, 'block', turnOn);
}

function confirmPassword() {
  const password = document.getElementById('passwordInput').value.trim();
  if (!password) { alert('请输入密码'); document.getElementById('passwordInput').focus(); return; }
  if (password !== 'admin123') {
    alert('密码错误，请重新输入');
    document.getElementById('passwordInput').value = '';
    document.getElementById('passwordInput').focus();
    return;
  }
  if (auditPendingSwitch) {
    const { idx, dim, type, turnOn } = auditPendingSwitch;
    auditRules[idx].switches[dim][type] = turnOn;
    auditPendingSwitch = null;
    renderAuditTable();
  }
  closePasswordModal();
}

function closePasswordModal() {
  document.getElementById('passwordModal').classList.remove('is-visible');
  auditPendingSwitch = null;
}

function enterEditMode() {
  auditEditMode = true;
  document.getElementById('btnEnterEdit').style.display = 'none';
  document.getElementById('btnSaveAll').style.display = 'inline-flex';
  document.getElementById('btnCancelEdit').style.display = 'inline-flex';
  renderAuditTable();
}

function cancelEditMode() {
  auditEditMode = false;
  document.getElementById('btnEnterEdit').style.display = 'inline-flex';
  document.getElementById('btnSaveAll').style.display = 'none';
  document.getElementById('btnCancelEdit').style.display = 'none';
  renderAuditTable();
}

function showSaveModal() {
  auditEditMode = false;
  document.getElementById('btnEnterEdit').style.display = 'inline-flex';
  document.getElementById('btnSaveAll').style.display = 'none';
  document.getElementById('btnCancelEdit').style.display = 'none';
  renderAuditTable();
  alert('保存成功');
}

function addAuditRule() {
  const newId = 'R-' + String(auditRules.length + 1).padStart(3, '0');
  const ds = Object.keys(DATA_SOURCE_MAP)[0];
  auditRules.push({
    id: newId, dataSource: ds, workspace: (DATA_SOURCE_MAP[ds] || [])[0] || '', project: PROJECT_OPTIONS[0], nature: NATURE_OPTIONS[0], type: TYPE_OPTIONS[0], subType: SUBTYPE_OPTIONS[0],
    thresholds: {
      cardLimit: { manual: 0, auto: 0 }, runDays: { manual: 0, auto: 0 },
      trainFreq: { manual: 0, auto: 0 }, gpuUtil: { manual: 0, auto: 0 }
    },
    switches: {
      cardLimit: { alert: false, block: false }, runDays: { alert: false, block: false },
      trainFreq: { alert: false, block: false }, gpuUtil: { alert: false, block: false }
    }
  });
  renderAuditTable();
}

function deleteAuditRule(idx) {
  if (!confirm('确定删除此审核规则？')) return;
  auditRules.splice(idx, 1);
  renderAuditTable();
}

function regenerateRuleId() {
  auditRules.forEach((r, i) => { r.id = 'R-' + String(i + 1).padStart(3, '0'); });
}

// ===================== 白名单（全新设计） =====================
let whitelist = [
  { id: 1, taskId: 'TASK-001', expireAt: '2027-07-05T23:59', createdAt: '2024-06-05 09:00:00', createdBy: '系统管理员', remark: '基线测试' },
  { id: 2, taskId: 'TASK-015', expireAt: '2026-12-31T23:59', createdAt: '2024-06-06 14:20:00', createdBy: '张三', remark: '紧急任务' },
  { id: 3, taskId: 'TASK-042', expireAt: '2026-06-10T23:59', createdAt: '2024-06-07 08:10:00', createdBy: '李四', remark: '即将过期' },
  { id: 4, taskId: 'TASK-088', expireAt: '2024-05-20T23:59', createdAt: '2024-04-10 10:00:00', createdBy: '王五', remark: '测试' },
  { id: 5, taskId: 'TASK-201', expireAt: '2027-01-15T23:59', createdAt: '2024-06-07 11:00:00', createdBy: '当前用户', remark: '长期任务' }
];

let whitelistSelected = new Set();
let expiredExpanded = false;

function isExpired(item) {
  return new Date(item.expireAt) < new Date();
}

function formatExpireDisplay(isoStr) {
  const d = new Date(isoStr);
  const now = new Date();
  const diffMs = d - now;
  const diffDays = Math.ceil(diffMs / (1000 * 60 * 60 * 24));
  const dateStr = d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0');
  if (diffMs < 0) return `<span class="expire-over">${dateStr} (已过期)</span>`;
  if (diffDays <= 7) return `<span class="expire-soon">${dateStr} (剩余${diffDays}天)</span>`;
  return dateStr;
}

function getFilteredWhitelist() {
  const search = (document.getElementById('whitelistSearch')?.value || '').trim().toLowerCase();
  return whitelist.filter(w => {
    if (!search) return true;
    const text = (w.taskId + ' ' + w.remark + ' ' + w.createdBy).toLowerCase();
    return text.includes(search);
  });
}

function renderWhitelist() {
  const filtered = getFilteredWhitelist();
  const activeItems = filtered.filter(w => !isExpired(w));
  const expiredItems = filtered.filter(w => isExpired(w));

  // 更新过期数量徽章
  const allExpired = whitelist.filter(w => isExpired(w));
  document.getElementById('expiredCountBadge').textContent = allExpired.length;

  // 渲染当前有效
  const activeContainer = document.getElementById('whitelistActiveArea');
  if (activeItems.length === 0) {
    activeContainer.innerHTML = `
      <div class="whitelist-empty-row" style="text-align:center;padding:var(--space-8);color:var(--text-tertiary);">
        ${filtered.length === 0 && whitelist.length > 0 ? '没有匹配的白名单记录' : whitelist.length === 0 ? '暂无白名单任务，点击「新增」添加' : '当前没有未过期的白名单任务'}
      </div>`;
  } else {
    activeContainer.innerHTML = `
      <table class="whitelist-table">
        <thead>
          <tr>
            <th>任务名称</th>
            <th>过期时间</th>
            <th>添加时间</th>
            <th>添加人</th>
            <th>备注</th>
            <th style="width:60px; text-align:center;">操作</th>
          </tr>
        </thead>
        <tbody>
          ${activeItems.map(item => `
            <tr data-wid="${item.id}">
              <td><input type="text" class="cell-input" value="${escapeHtml(item.taskId)}" placeholder="任务名称" onchange="updateWhitelist(${item.id}, 'taskId', this.value)"></td>
              <td><input type="datetime-local" class="cell-input" style="min-width:160px;" value="${item.expireAt}" onchange="updateWhitelist(${item.id}, 'expireAt', this.value); renderWhitelist();"></td>
              <td class="cell-time">${item.createdAt}</td>
              <td><input type="text" class="cell-input" value="${escapeHtml(item.createdBy)}" placeholder="添加人" onchange="updateWhitelist(${item.id}, 'createdBy', this.value)"></td>
              <td><input type="text" class="cell-input" value="${escapeHtml(item.remark)}" placeholder="备注" onchange="updateWhitelist(${item.id}, 'remark', this.value)"></td>
              <td class="cell-actions"><button class="btn btn-danger btn-icon btn-sm" onclick="deleteWhitelistRow(${item.id})" title="删除">${icons.trash2}</button></td>
            </tr>
          `).join('')}
        </tbody>
      </table>
    `;
  }

  // 渲染已过期
  const expiredContainer = document.getElementById('whitelistExpiredArea');
  if (expiredItems.length === 0) {
    expiredContainer.innerHTML = '<div class="whitelist-empty-row" style="text-align:center;padding:var(--space-6);color:var(--text-tertiary);">暂无已过期记录</div>';
  } else {
    expiredContainer.innerHTML = `
      <table class="whitelist-table">
        <thead>
          <tr>
            <th>任务名称</th>
            <th>过期时间</th>
            <th>添加时间</th>
            <th>添加人</th>
            <th>备注</th>
            <th style="width:60px; text-align:center;">操作</th>
          </tr>
        </thead>
        <tbody>
          ${expiredItems.map(item => `
            <tr data-wid="${item.id}" style="opacity:0.7;">
              <td>${escapeHtml(item.taskId)}</td>
              <td class="expire-over">${item.expireAt.replace('T', ' ')}</td>
              <td class="cell-time">${item.createdAt}</td>
              <td>${escapeHtml(item.createdBy)}</td>
              <td>${escapeHtml(item.remark) || '-'}</td>
              <td class="cell-actions"><button class="btn btn-danger btn-icon btn-sm" onclick="deleteWhitelistRow(${item.id})" title="删除">${icons.trash2}</button></td>
            </tr>
          `).join('')}
        </tbody>
      </table>
    `;
  }
}

function toggleExpiredSection() {
  expiredExpanded = !expiredExpanded;
  document.getElementById('expiredToggleIcon').classList.toggle('is-expanded', expiredExpanded);
  document.getElementById('expiredBody').classList.toggle('is-expanded', expiredExpanded);
}

// 新增单行
function openAddWhitelistModal() {
  document.getElementById('wlTaskId').value = '';
  document.getElementById('wlExpireAt').value = '';
  document.getElementById('wlRemark').value = '';
  document.querySelectorAll('.expire-quick-btn').forEach(b => b.classList.remove('is-active'));
  document.getElementById('addWhitelistModal').classList.add('is-visible');
  setTimeout(() => document.getElementById('wlTaskId').focus(), 100);
}
function closeAddWhitelistModal() {
  document.getElementById('addWhitelistModal').classList.remove('is-visible');
}
function setExpireQuick(days) {
  const d = new Date();
  d.setDate(d.getDate() + days);
  const iso = d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0') + 'T23:59';
  document.getElementById('wlExpireAt').value = iso;
  document.querySelectorAll('.expire-quick-btn').forEach(b => b.classList.remove('is-active'));
  event.target.classList.add('is-active');
}
function confirmAddWhitelist() {
  const taskId = document.getElementById('wlTaskId').value.trim();
  const expireAt = document.getElementById('wlExpireAt').value;
  const remark = document.getElementById('wlRemark').value.trim();
  if (!taskId) { alert('请输入任务名称'); return; }
  if (!expireAt) { alert('请选择过期时间'); return; }
  const newId = whitelist.length > 0 ? Math.max(...whitelist.map(w => w.id)) + 1 : 1;
  whitelist.push({ id: newId, taskId, expireAt, createdAt: formatNow(), createdBy: '当前用户', remark });
  renderWhitelist();
  closeAddWhitelistModal();
}

function updateWhitelist(id, field, value) {
  const item = whitelist.find(w => w.id === id);
  if (item) item[field] = value;
}

function deleteWhitelistRow(id) {
  if (!confirm('确定删除此白名单记录？')) return;
  whitelist = whitelist.filter(w => w.id !== id);
  whitelistSelected.delete(id);
  renderWhitelist();
}

// ===================== 通用工具 =====================
function escapeHtml(text) {
  if (!text) return '';
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function formatNow() {
  const d = new Date();
  return d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0') + ' ' +
    String(d.getHours()).padStart(2,'0') + ':' + String(d.getMinutes()).padStart(2,'0') + ':' + String(d.getSeconds()).padStart(2,'0');
}

window.onclick = function(e) {
  const passwordModal = document.getElementById('passwordModal');
  const addWhitelistModal = document.getElementById('addWhitelistModal');
  if (e.target === passwordModal) closePasswordModal();
  if (e.target === addWhitelistModal) closeAddWhitelistModal();

  // 点击下拉外部时关闭下拉
  if (activeDropdown && !activeDropdown.contains(e.target)) {
    activeDropdown.classList.remove('is-visible');
    activeDropdown = null;
  }
};

// 初始化
renderRules();
renderAuditTable();
renderWhitelist();
</script>
</body>
</html>
'''

with open(out_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Done writing', out_path)
