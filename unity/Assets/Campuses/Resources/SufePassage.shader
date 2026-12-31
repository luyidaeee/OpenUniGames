Shader "Foldbook/SufePassage"
{
    Properties { _MainTex("Solar terms", 2D)="white" {} }
    SubShader
    {
        Tags { "RenderType"="Opaque" }
        Pass
        {
            Cull Off
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex;
            struct In { float4 vertex:POSITION; float3 normal:NORMAL; half4 tint:COLOR; };
            struct Out { float4 pos:SV_POSITION; float3 p:TEXCOORD0; float3 n:TEXCOORD1; half3 tint:COLOR; };
            Out vert(In v)
            {
                Out o;
                o.pos=UnityObjectToClipPos(v.vertex);
                o.p=v.vertex.xyz;
                o.n=v.normal;
                o.tint=v.tint.rgb;
                return o;
            }

            // Twelve panels per side, looping back on the opposite wall.
            float2 printUV(float3 p)
            {
                float z=clamp(p.z*.25,.001,11.999);
                float frame=p.x<0?floor(z):23-floor(z);
                float2 uv=float2(p.x<0?frac(z):1-frac(z),(p.y-.352)/2.196);
                float2 tile=float2(fmod(frame,4),5-floor(frame*.25));
                return (tile+clamp(uv,.012,.988))/float2(4,6);
            }
            half4 frag(Out i):SV_Target
            {
                float3 p=i.p;
                float x=abs(p.x);
                float3 eye=mul(unity_WorldToObject,float4(_WorldSpaceCameraPos,1)).xyz;
                float3 dir=normalize(p-eye);
                half3 c=i.tint;
                float light=saturate(1-abs(frac(p.z*.25)-.5)*2);
                float grit=frac(52.982*frac(dot(floor(p.xz*164),float2(.06711,.00584))));
                if (abs(x-2.948)<.0015 && p.y>.34 && p.y<2.56 && p.z>0 && p.z<48)
                {
                    c=tex2D(_MainTex,printUV(p)).rgb*1.06+.03;
                    c*=.952+.048*light;
                }
                else if (abs(p.y)<.001 && abs(i.n.y)>.9)
                {
                    // Broad, softened reflections of the light boxes in the terrazzo.
                    float3 bounce=reflect(dir,float3(0,1,0));
                    float t=(2.95-sign(bounce.x)*p.x)/max(abs(bounce.x),.001);
                    float3 wall=p+bounce*t;
                    half3 poster=tex2Dlod(_MainTex,float4(printUV(wall),0,4.5)).rgb;
                    float glow=smoothstep(.12,.64,wall.y)*(1-smoothstep(2.1,3.1,wall.y));
                    glow*=saturate(min(wall.z,48-wall.z));
                    float2 grid=abs(frac(p.xz*1.25+.5)-.5);
                    float2 w=max(fwidth(p.xz)*1.3,.001);
                    float2 seam=1-smoothstep(.002,.003+w,grid);
                    float joint=max(seam.x,seam.y)*saturate(.035/max(w.x,w.y));
                    c=lerp(half3(.49,.536,.552)+.044*light,poster,.49*glow);
                    c+=.055*(grit-.5)-joint*.14+.06*x/3;
                    c*=1-.15*smoothstep(2.53,3,x);
                }
                else
                {
                    float3 n=normalize(i.n);
                    float diffuse=.806+.13*n.y+.12*abs(n.x)+.074*light;
                    c*=diffuse;
                    c+=.047*pow(1-saturate(abs(dot(n,dir))),3);
                    if (i.tint.r>.955 && i.tint.g>.92) c=i.tint*1.04;
                }
                float distanceFog=saturate(length(eye-p)*.0047);
                return half4(lerp(c,half3(.795,.855,.883),distanceFog),1);
            }
            ENDCG
        }
    }
}
