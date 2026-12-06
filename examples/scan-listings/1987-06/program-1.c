#define   TWO  2

/*   long definition needs backslash    */
#define   LONG_MSG  "This is a too\
long message."

#define   FOUR     TWO*TWO

#define   PX       printf("X is %d.\n", x);
#define   PF       printf("FOUR is %d.\n", FOUR);

main()
{
    int  x = TWO;

    PX;
    PF;
}   /*  main */

