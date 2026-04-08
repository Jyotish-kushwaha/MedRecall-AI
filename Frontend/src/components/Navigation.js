// Navigation.js
export function renderNavigation(role, activePath) {
    const nav = document.createElement('nav');
    nav.className = 'glass-panel flex-between';
    nav.style.borderRadius = '0 0 16px 16px';
    nav.style.borderTop = 'none';
    nav.style.padding = '1rem 2rem';
    nav.style.marginBottom = '2rem';
    nav.style.position = 'sticky';
    nav.style.top = '0';
    nav.style.zIndex = '100';

    const leftGroup = document.createElement('div');
    leftGroup.style.display = 'flex';
    leftGroup.style.alignItems = 'center';
    leftGroup.style.gap = '2rem';

    const brand = document.createElement('h2');
    brand.className = 'text-cyan';
    brand.style.margin = '0';
    brand.textContent = 'MediRecall AI';
    leftGroup.appendChild(brand);

    const links = document.createElement('div');
    links.style.display = 'flex';
    links.style.gap = '1rem';
    
    // We only have one main dashboard per role right now, but we can setup links if we expand.
    // For now, it just shows current role.
    const roleBadge = document.createElement('span');
    roleBadge.className = 'text-muted';
    roleBadge.style.fontSize = '0.9rem';
    roleBadge.style.textTransform = 'capitalize';
    roleBadge.textContent = `${role} Portal`;
    links.appendChild(roleBadge);
    
    leftGroup.appendChild(links);

    const logoutBtn = document.createElement('button');
    logoutBtn.className = 'btn btn-outline';
    logoutBtn.textContent = 'Sign Out';
    logoutBtn.onclick = () => window.logout();

    nav.appendChild(leftGroup);
    nav.appendChild(logoutBtn);

    return nav;
}
