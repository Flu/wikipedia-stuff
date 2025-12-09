SELECT * FROM "eMagiz-5".notifications
WHERE userIdToNotify=1;

update "eMagiz-5".notifications
set comment = 'A new CVE requires an assessment',
title = 'New CVE imported'
where id = 1;