// Init Lucide icons
lucide.createIcons();

// ===== Page Titles =====
const pageTitles = {
  dashboard: '首页概览',
  tasks: '审核任务',
  rules: '审核规则',
  ops: '运营管理',
  members: '成员管理'
};

// ===== Page Switcher =====
function switchPage(pageId, navEl) {
  document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
  if (navEl) navEl.classList.add('active');

  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.getElementById('page-' + pageId).classList.add('active');

  document.getElementById('pageTitle').textContent = pageTitles[pageId];
}

// ===== Copy Task Name =====
document.querySelectorAll('.copy-task-name-btn').forEach(btn => {
  btn.addEventListener('click', (e) => {
    e.stopPropagation();
    const name = btn.getAttribute('data-copy-name');
    if (name) {
      navigator.clipboard.writeText(name).then(() => {
        const original = btn.innerHTML;
        btn.innerHTML = '<i data-lucide="check" style="width:14px;"></i>';
        lucide.createIcons();
        setTimeout(() => {
          btn.innerHTML = '<i data-lucide="copy"></i>';
          lucide.createIcons();
        }, 1000);
      });
    }
  });
});

// ===== Expand/Collapse Secondary Row =====
function initExpand() {
  document.querySelectorAll('.primary-row').forEach(row => {
    const expandBtn = row.querySelector('.expand-btn');
    if (!expandBtn) return;
    const taskId = row.getAttribute('data-task-id');
    const secondary = document.querySelector(`.secondary-row[data-parent="${taskId}"]`);
    if (!secondary) return;

    secondary.style.display = 'none';
    expandBtn.setAttribute('data-expand', 'false');
    const icon = expandBtn.querySelector('i');
    if (icon) icon.setAttribute('data-lucide', 'chevron-right');

    expandBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const isExpanded = expandBtn.getAttribute('data-expand') === 'true';
      if (isExpanded) {
        secondary.style.display = 'none';
        secondary.setAttribute('data-expanded', 'false');
        expandBtn.setAttribute('data-expand', 'false');
        expandBtn.querySelector('i')?.setAttribute('data-lucide', 'chevron-right');
      } else {
        secondary.style.display = 'table-row';
        secondary.setAttribute('data-expanded', 'true');
        expandBtn.setAttribute('data-expand', 'true');
        expandBtn.querySelector('i')?.setAttribute('data-lucide', 'chevron-down');
      }
      lucide.createIcons();
    });
  });
}

// ===== Date Range Picker =====
function toggleRangePanel(panelId) {
  const panel = document.getElementById(panelId);
  if (!panel) return;
  const isOpen = panel.classList.contains('open');
  document.querySelectorAll('.range-picker-panel.open').forEach(p => p.classList.remove('open'));
  if (!isOpen) panel.classList.add('open');
}

function setPreset(prefix, value) {
  document.getElementById(prefix + 'Label').textContent = value;
  document.getElementById(prefix + 'Panel').classList.remove('open');
  const panel = document.getElementById(prefix + 'Panel');
  panel.querySelectorAll('.range-presets button').forEach(btn => {
    btn.classList.toggle('active', btn.textContent === value);
  });
}

function confirmCustomRange(prefix) {
  const start = document.getElementById(prefix + 'Start').value;
  const end = document.getElementById(prefix + 'End').value;
  if (!start || !end) return;
  document.getElementById(prefix + 'Label').textContent = start.replace('T', ' ') + ' ~ ' + end.replace('T', ' ');
  document.getElementById(prefix + 'Panel').classList.remove('open');
  const panel = document.getElementById(prefix + 'Panel');
  panel.querySelectorAll('.range-presets button').forEach(btn => btn.classList.remove('active'));
}

// Close range panel on outside click
document.addEventListener('click', function(e) {
  if (!e.target.closest('.range-picker')) {
    document.querySelectorAll('.range-picker-panel.open').forEach(p => p.classList.remove('open'));
  }
});

// ===== Pagination =====
let paginationState = {
  currentPage: 1,
  pageSize: 10,
  totalItems: 0
};

function initPagination() {
  const allPrimaryRows = document.querySelectorAll('#taskTableBody .primary-row');
  paginationState.totalItems = allPrimaryRows.length;
  const totalEl = document.getElementById('totalCount');
  if (totalEl) totalEl.textContent = paginationState.totalItems;
  renderTablePage();
}

function renderTablePage() {
  const allPrimaryRows = document.querySelectorAll('#taskTableBody .primary-row');
  const start = (paginationState.currentPage - 1) * paginationState.pageSize;
  const end = start + paginationState.pageSize;

  allPrimaryRows.forEach((row, index) => {
    const isVisible = index >= start && index < end;
    row.style.display = isVisible ? 'table-row' : 'none';

    const taskId = row.getAttribute('data-task-id');
    const secondaryRow = document.querySelector(`.secondary-row[data-parent="${taskId}"]`);
    if (secondaryRow) {
      if (!isVisible) {
        secondaryRow.style.display = 'none';
      } else {
        const isExpanded = secondaryRow.getAttribute('data-expanded') === 'true';
        secondaryRow.style.display = isExpanded ? 'table-row' : 'none';
      }
    }
  });

  renderPaginationNav();
}

function renderPaginationNav() {
  const nav = document.getElementById('paginationNav');
  if (!nav) return;
  const totalPages = Math.ceil(paginationState.totalItems / paginationState.pageSize) || 1;
  let html = '';

  html += `<button onclick="goToPage(${paginationState.currentPage - 1})" ${paginationState.currentPage === 1 ? 'disabled' : ''}>上一页</button>`;

  for (let i = 1; i <= totalPages; i++) {
    html += `<button class="${i === paginationState.currentPage ? 'active' : ''}" onclick="goToPage(${i})">${i}</button>`;
  }

  html += `<button onclick="goToPage(${paginationState.currentPage + 1})" ${paginationState.currentPage === totalPages ? 'disabled' : ''}>下一页</button>`;

  nav.innerHTML = html;
}

function goToPage(page) {
  const totalPages = Math.ceil(paginationState.totalItems / paginationState.pageSize) || 1;
  if (page < 1 || page > totalPages) return;
  paginationState.currentPage = page;
  renderTablePage();
}

function changePageSize() {
  const sizeSelect = document.getElementById('pageSize');
  if (!sizeSelect) return;
  paginationState.pageSize = parseInt(sizeSelect.value);
  paginationState.currentPage = 1;
  renderTablePage();
}

// ===== Audit Drawer =====
function openAuditDrawer(taskId, taskName) {
  document.getElementById('modalTaskId').textContent = taskId;
  document.getElementById('modalTaskName').textContent = taskName;
  document.getElementById('auditDrawer').classList.add('open');
}

function closeAuditDrawer() {
  document.getElementById('auditDrawer').classList.remove('open');
  document.getElementById('interceptItemsGroup').style.display = 'none';
  document.getElementById('drawerQualification').value = '';
  document.getElementById('drawerResult').value = '';
  document.getElementById('drawerRemark').value = '';
}

function toggleInterceptItems(value) {
  document.getElementById('interceptItemsGroup').style.display = (value === 'intercept') ? 'block' : 'none';
}

function forceIntercept() {
  if (confirm('强制拦截将直接终止该任务并释放资源，是否确认？')) {
    document.getElementById('drawerResult').value = 'intercept';
    document.getElementById('interceptItemsGroup').style.display = 'block';
  }
}

function submitAudit() {
  const qual = document.getElementById('drawerQualification').value;
  const result = document.getElementById('drawerResult').value;
  if (!qual) { alert('请选择问题分类'); return; }
  if (!result) { alert('请选择审核结果'); return; }
  if (result === 'intercept') {
    const checked = document.querySelectorAll('#interceptItemsGroup input:checked');
    if (checked.length === 0) { alert('请选择至少一项拦截原因'); return; }
  }
  closeAuditDrawer();
}

// Close drawer on overlay click
document.getElementById('auditDrawer').addEventListener('click', function(e) {
  if (e.target === this) closeAuditDrawer();
});

// Escape to close drawer
document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') closeAuditDrawer();
});

// ===== Time Filter Switcher =====
function switchTimeFilter(el, period) {
  document.querySelectorAll('.time-filter-tab').forEach(tab => tab.classList.remove('active'));
  el.classList.add('active');

  const customRange = document.getElementById('customDateRange');
  if (period === 'custom') {
    customRange.classList.add('open');
  } else {
    customRange.classList.remove('open');
  }
}

// ===== Multi-select Dropdown Toggle =====
function toggleMultiSelect(trigger) {
  const dropdown = trigger.nextElementSibling;
  const isOpen = dropdown.classList.contains('open');
  document.querySelectorAll('.multi-select-dropdown.open').forEach(d => d.classList.remove('open'));
  if (!isOpen) dropdown.classList.add('open');
}

document.addEventListener('click', function(e) {
  if (!e.target.closest('.multi-select-wrap')) {
    document.querySelectorAll('.multi-select-dropdown.open').forEach(d => d.classList.remove('open'));
  }
});

// ===== Initialize =====
initExpand();
initPagination();
