#include <stdio.h>
#include <unistd.h>
#include <sys/utsname.h>

int main(void) {
    struct utsname sys_info;

    printf("=======================================\n");
    printf(" ASUS RT-AC1200 Static Binary Test\n");
    printf("=======================================\n");

    if (uname(&sys_info) == 0) {
        printf("System OS   : %s\n", sys_info.sysname);
        printf("Node Name   : %s\n", sys_info.nodename);
        printf("Release     : %s\n", sys_info.release);
        printf("Version     : %s\n", sys_info.version);
        printf("Architecture: %s\n", sys_info.machine);
    } else {
        perror("uname failed");
    }

    printf("---------------------------------------\n");
    printf("Execution successful on target router!\n");
    printf("=======================================\n");

    return 0;
}
